import argparse
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def generate_pdf(input_path, output_path, lang=None):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Convert file path to file:// URL (optionally with ?lang=)
        file_url = Path(input_path).resolve().as_uri()
        if lang:
            file_url += f"?lang={lang}"
        print(f"Opening: {file_url}")

        page.goto(file_url)

        # index.html redirects to the CV selected in config.js
        if Path(input_path).name == "index.html":
            page.wait_for_url(lambda url: not url.split("?")[0].endswith("/index.html"))

        # Wait for fonts and content
        page.wait_for_load_state("networkidle")
        print(f"Rendering: {page.url}")

        print("Generating PDF...")
        page.pdf(
            path=output_path,
            format="A4",
            prefer_css_page_size=True,
            print_background=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )

        print(f"PDF saved to: {output_path}")
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export the CV HTML to an A4 PDF.")
    parser.add_argument(
        "input_html",
        nargs="?",
        default="index.html",
        help="HTML file (default: index.html, which opens the CV chosen in config.js)",
    )
    parser.add_argument(
        "output_pdf", nargs="?", default="CV.pdf", help="Output PDF (default: CV.pdf)"
    )
    parser.add_argument(
        "--lang", choices=["en", "zh"], help="Language for the Hungary CV (en or zh)"
    )
    args = parser.parse_args()

    output_file = (
        args.output_pdf if args.output_pdf.endswith(".pdf") else args.output_pdf + ".pdf"
    )

    if not os.path.exists(args.input_html):
        print(f"Error: File {args.input_html} not found.")
        sys.exit(1)

    generate_pdf(args.input_html, output_file, args.lang)
