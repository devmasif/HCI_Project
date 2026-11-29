import argparse
import re
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PdfReadError


def normalize_text(text: str) -> str:
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def convert_pdf(input_path: Path, output_path: Path | None = None) -> Path:
    if not input_path.is_file():
        raise FileNotFoundError(f"PDF file not found: {input_path}")

    output_path = output_path or input_path.with_suffix(".md")
    if output_path.resolve() == input_path.resolve():
        raise ValueError("The Markdown output path must differ from the PDF path.")

    reader = PdfReader(str(input_path))
    sections = [f"# {input_path.stem}"]

    for page_number, page in enumerate(reader.pages, start=1):
        text = normalize_text(page.extract_text(extraction_mode="layout") or "")
        if not text:
            text = "_No extractable text on this page._"
        sections.append(f"## Page {page_number}\n\n{text}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    return output_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract text from a PDF into a page-separated Markdown file."
    )
    parser.add_argument("pdf", type=Path, help="PDF file to convert")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Markdown output path (default: same name as the PDF with a .md extension)",
    )
    args = parser.parse_args()

    try:
        output_path = convert_pdf(args.pdf, args.output)
    except (OSError, PdfReadError, ValueError) as error:
        parser.error(str(error))

    print(f"Created {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())