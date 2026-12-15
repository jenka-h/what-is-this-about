#!/usr/bin/env python3
"""Extract text and candidate slide/embedded images from PDF and PPTX files.

Uses only Python's standard library plus optional Poppler CLI tools
(`pdftotext`, `pdftoppm`, `pdfimages`) and LibreOffice (`soffice`) when present.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

SUPPORTED_EXTENSIONS = {".pdf", ".pptx"}
A_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
R_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
REL_NS = "{http://schemas.openxmlformats.org/package/2006/relationships}"


def slugify(name: str) -> str:
    """Return a filesystem-safe stem."""
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("_")
    return cleaned or "document"


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    """Run an external tool and raise a clear error on failure."""
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(cmd)}\n{result.stderr.strip()}"
        )
    return result


def discover_inputs(input_path: Path) -> list[Path]:
    """Collect supported PDF/PPTX files from a file or directory."""
    if input_path.is_file():
        if input_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file type: {input_path}")
        return [input_path]
    if input_path.is_dir():
        files = sorted(
            p
            for p in input_path.rglob("*")
            if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
        )
        if not files:
            raise ValueError(f"No PDF or PPTX files found under: {input_path}")
        return files
    raise FileNotFoundError(f"Input path does not exist: {input_path}")


def extract_pdf(
    pdf_path: Path,
    doc_out_dir: Path,
    dpi: int,
    extract_embedded: bool,
) -> dict:
    """Extract per-page text, rendered PNGs, and optional embedded images from a PDF."""
    doc_out_dir.mkdir(parents=True, exist_ok=True)
    pages_dir = doc_out_dir / "pages"
    pages_dir.mkdir(exist_ok=True)

    if not shutil.which("pdftotext"):
        raise RuntimeError("pdftotext is required to extract PDF text.")
    if not shutil.which("pdftoppm"):
        raise RuntimeError("pdftoppm is required to render PDF pages as PNGs.")

    text_res = run_cmd(["pdftotext", "-layout", str(pdf_path), "-"])
    raw_pages = text_res.stdout.split("\f")
    if raw_pages and raw_pages[-1].strip() == "":
        raw_pages = raw_pages[:-1]

    page_prefix = pages_dir / "page"
    run_cmd(["pdftoppm", "-png", "-r", str(dpi), str(pdf_path), str(page_prefix)])
    rendered_pages = sorted(pages_dir.glob("page-*.png"))

    embedded_files: list[str] = []
    if extract_embedded and shutil.which("pdfimages"):
        embedded_dir = doc_out_dir / "embedded"
        embedded_dir.mkdir(exist_ok=True)
        run_cmd(["pdfimages", "-png", str(pdf_path), str(embedded_dir / "img")])
        embedded_files = [str(p) for p in sorted(embedded_dir.glob("img-*.png"))]

    total_pages = max(len(raw_pages), len(rendered_pages))
    items = []
    for idx in range(total_pages):
        page_text = raw_pages[idx].strip() if idx < len(raw_pages) else ""
        image_path = str(rendered_pages[idx]) if idx < len(rendered_pages) else None
        items.append(
            {
                "index": idx + 1,
                "text": page_text,
                "text_length": len(page_text),
                "rendered_image": image_path,
                "embedded_media": [],
                "notes": "",
            }
        )

    return {
        "source": str(pdf_path),
        "type": "pdf",
        "count": len(items),
        "embedded_images": embedded_files,
        "items": items,
    }


def extract_xml_paragraphs(xml_bytes: bytes) -> str:
    """Extract text grouped by paragraphs from a DrawingML XML file."""
    root = ET.fromstring(xml_bytes)
    paragraphs: list[str] = []
    for para in root.iter(f"{A_NS}p"):
        runs = [node.text for node in para.iter(f"{A_NS}t") if node.text]
        line = "".join(runs).strip()
        if line:
            paragraphs.append(line)
    return "\n".join(paragraphs)


def slide_sort_key(member_name: str) -> int:
    match = re.search(r"slide(\d+)\.xml$", member_name)
    return int(match.group(1)) if match else 0


def resolve_slide_rels(zf: zipfile.ZipFile, slide_num: int) -> tuple[list[str], str | None]:
    """Return referenced media archive paths and optional notes archive path for a slide."""
    rels_name = f"ppt/slides/_rels/slide{slide_num}.xml.rels"
    if rels_name not in zf.namelist():
        return [], None

    rels_root = ET.fromstring(zf.read(rels_name))
    media_targets: list[str] = []
    notes_target: str | None = None

    for rel in rels_root.findall(f"{REL_NS}Relationship"):
        target = rel.attrib.get("Target", "")
        rel_type = rel.attrib.get("Type", "")
        resolved = str(Path("ppt/slides", target).as_posix())
        # Normalize ../ segments inside archive paths.
        parts: list[str] = []
        for part in resolved.split("/"):
            if part == "..":
                if parts:
                    parts.pop()
            elif part and part != ".":
                parts.append(part)
        norm_target = "/".join(parts)

        if "notesSlide" in rel_type and norm_target in zf.namelist():
            notes_target = norm_target
        elif "/image" in rel_type and norm_target in zf.namelist():
            media_targets.append(norm_target)

    return media_targets, notes_target


def maybe_render_pptx(pptx_path: Path, doc_out_dir: Path, dpi: int) -> list[Path]:
    """Render PPTX slides to PNGs if LibreOffice and pdftoppm are available."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice or not shutil.which("pdftoppm"):
        return []

    render_dir = doc_out_dir / "rendered_pdf"
    pages_dir = doc_out_dir / "pages"
    render_dir.mkdir(exist_ok=True)
    pages_dir.mkdir(exist_ok=True)

    run_cmd([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(render_dir), str(pptx_path)])
    converted_pdfs = sorted(render_dir.glob("*.pdf"))
    if not converted_pdfs:
        return []

    run_cmd(["pdftoppm", "-png", "-r", str(dpi), str(converted_pdfs[0]), str(pages_dir / "slide")])
    return sorted(pages_dir.glob("slide-*.png"))


def extract_pptx(
    pptx_path: Path,
    doc_out_dir: Path,
    dpi: int,
    render_pptx: bool,
) -> dict:
    """Extract slide text, speaker notes, embedded media, and optional renders from PPTX."""
    doc_out_dir.mkdir(parents=True, exist_ok=True)
    media_dir = doc_out_dir / "media"
    media_dir.mkdir(exist_ok=True)

    rendered_pages = maybe_render_pptx(pptx_path, doc_out_dir, dpi) if render_pptx else []
    copied_media_cache: dict[str, str] = {}
    items = []

    with zipfile.ZipFile(pptx_path, "r") as zf:
        slide_names = sorted(
            (n for n in zf.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
            key=slide_sort_key,
        )
        for idx, slide_name in enumerate(slide_names):
            slide_num = slide_sort_key(slide_name)
            slide_text = extract_xml_paragraphs(zf.read(slide_name))
            media_targets, notes_target = resolve_slide_rels(zf, slide_num)

            notes_text = ""
            if notes_target:
                notes_text = extract_xml_paragraphs(zf.read(notes_target))

            slide_media_paths: list[str] = []
            for archive_media in media_targets:
                if archive_media not in copied_media_cache:
                    out_name = f"slide{slide_num:03d}_{Path(archive_media).name}"
                    out_file = media_dir / out_name
                    out_file.write_bytes(zf.read(archive_media))
                    copied_media_cache[archive_media] = str(out_file)
                slide_media_paths.append(copied_media_cache[archive_media])

            rendered_image = str(rendered_pages[idx]) if idx < len(rendered_pages) else None
            items.append(
                {
                    "index": slide_num,
                    "text": slide_text,
                    "text_length": len(slide_text),
                    "rendered_image": rendered_image,
                    "embedded_media": slide_media_paths,
                    "notes": notes_text,
                }
            )

    return {
        "source": str(pptx_path),
        "type": "pptx",
        "count": len(items),
        "embedded_images": sorted(copied_media_cache.values()),
        "items": items,
    }


def write_markdown_dump(documents: list[dict], output_file: Path) -> None:
    """Write a readable Markdown summary of extracted slide/page text."""
    lines = ["# Extracted Lecture Content", ""]
    for doc in documents:
        source_name = Path(doc["source"]).name
        lines.append(f"## {source_name} ({doc['type'].upper()}, {doc['count']} pages/slides)")
        lines.append("")
        for item in doc["items"]:
            lines.append(f"### Page/Slide {item['index']}")
            if item["rendered_image"]:
                lines.append(f"- Rendered image: `{item['rendered_image']}`")
            if item["embedded_media"]:
                media_list = ", ".join(f"`{m}`" for m in item["embedded_media"])
                lines.append(f"- Embedded media: {media_list}")
            lines.append("")
            lines.append(item["text"] or "_(no extractable text — inspect visual image)_")
            if item["notes"]:
                lines.append("")
                lines.append(f"> **Speaker Notes:** {item['notes']}")
            lines.append("")
    output_file.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract text, slide renders, and embedded media from PDF/PPTX files."
    )
    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Path to a .pdf/.pptx file or directory containing slides.",
    )
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Temporary output directory for manifest.json, extracted_text.md, and images.",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=150,
        help="PNG rendering resolution in DPI (default: 150).",
    )
    parser.add_argument(
        "--extract-embedded",
        action="store_true",
        help="Also extract raw embedded PDF images via pdfimages.",
    )
    parser.add_argument(
        "--render-pptx",
        action="store_true",
        help="Render PPTX slides to PNGs if LibreOffice (soffice) is installed.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    inputs = discover_inputs(args.input)
    args.output.mkdir(parents=True, exist_ok=True)

    documents: list[dict] = []
    for idx, src in enumerate(inputs, start=1):
        doc_dir = args.output / f"{idx:02d}_{slugify(src.stem)}"
        ext = src.suffix.lower()
        if ext == ".pdf":
            documents.append(extract_pdf(src, doc_dir, args.dpi, args.extract_embedded))
        elif ext == ".pptx":
            documents.append(extract_pptx(src, doc_dir, args.dpi, args.render_pptx))

    manifest_path = args.output / "manifest.json"
    manifest_path.write_text(
        json.dumps({"documents": documents}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    text_dump_path = args.output / "extracted_text.md"
    write_markdown_dump(documents, text_dump_path)

    print(f"Processed {len(documents)} file(s).")
    print(f"Manifest: {manifest_path}")
    print(f"Extracted text: {text_dump_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
