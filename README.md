# ANN Premium CV

A modernized, dark-luxury HTML/CSS CV designed with three distinct layouts from a single codebase:

1. **Desktop Web**: A premium 60/40 two-column editorial composition.
2. **Mobile**: A readability-first, single-column responsive flow.
3. **Print/PDF**: A tailored A4 layout designed to export as a single-page PDF without content clipping.

## Features

* **Single Shared DOM**: No duplicated markup for different viewports.
* **No Javascript for Layout**: The layout relies entirely on CSS Grid, Flexbox, and fluid typography (`clamp()`).
* **System-Safe Typography**: Uses high-quality system font stacks (Iowan Old Style / Palatino for headings; Avenir Next / Segoe UI for body) to ensure fast, deterministic rendering locally without external network dependencies.
* **Premium Aesthetic**: Dark charcoal background with subtle gold/champagne accents, designed as a modernized homage to the original visual concept.
* **Print-Optimized**: Uses `@page` and `@media print` with exact `mm`/`pt` units and `break-inside` controls to guarantee a pristine, single-page A4 PDF export.

## Key Files

* `config.js` — Chooses which CV `index.html` opens (`region: 'hungary'` or `'taiwan'`).
* `index.html` — Entry page: reads `config.js` and opens the chosen CV.
* `hungary.html` — Hungary CV, English / 中文 (Traditional) with a language toggle.
* `taiwan.html` — Original Taiwan CV (unchanged).
* `styles.css` — The design system containing CSS variables, layout rules, and strict print overrides (shared by both CVs).
* `hungary.css` — Hungary-only additions: language toggle, "what you'll learn" lists, location line.
* `export_cv.py` — A Python Playwright script used to export the HTML to a PDF seamlessly.
* `validate_cv.py` — A lightweight Python validation harness to verify structural selectors, local asset loading, image alt text (accessibility), and PDF generation functionality.
* `cv.md` — The original text copy from which the HTML was generated.
* `ann_trx.png` — The profile photo.
* `images/` — Directory containing the 6 required certification badge icons.

## Choosing the CV (config.js)

Edit one word in `config.js`:

```js
window.CV_CONFIG = { region: 'hungary' };   // or 'taiwan'
```

`index.html` then opens `hungary.html` or `taiwan.html`. Both pages can also be opened directly.

## Language (Hungary CV)

The `EN | 中文` button at the top switches the language, and the browser remembers the choice.
A link can force a language with `?lang=en` or `?lang=zh`, for example `hungary.html?lang=zh`.
Ann's WhatsApp number is not shown on the page and is not written in plain text in the source. The three WhatsApp buttons in `hungary.html` (header, closing section, floating mobile button) get their link from a script at the end of the page, which decodes `WHATSAPP_CODE` (the number in Base64). To change the number:

```bash
printf '<country code + number, digits only>' | base64   # e.g. printf '36301234567' | base64
```

and paste the result into `WHATSAPP_CODE`. This keeps the number away from bots that collect phone numbers; anyone who opens the chat still sees it.

Link previews (WhatsApp, Instagram…) use `images/og-card.jpg`; the tab icon is `images/favicon.svg`.

## QR code (print / PDF only)

The Hungary PDF has a QR code under Certifications that links to the online CV in the same language:
`images/qr-en.svg` → `https://ann-cv.vercel.app/hungary.html?lang=en`, `images/qr-zh.svg` → `…?lang=zh`.
It is hidden on screen. If the site address changes, regenerate both files (needs `pip install segno`):

```bash
python3 -c "import segno
for l in ('en','zh'): segno.make(f'https://ann-cv.vercel.app/hungary.html?lang={l}', error='m').save(f'images/qr-{l}.svg', scale=4, border=0, dark='#111111', light=None, xmldecl=False)"
```

## Usage

### 1. View Locally
Simply open the `index.html` file in any modern web browser.
```bash
open index.html
```

### 2. Export to PDF
To generate the exact, single-page A4 PDF, run the export script. *(Requires Python 3 and Playwright).*
```bash
# Default: index.html (the CV chosen in config.js) → CV.pdf
python3 export_cv.py

# Hungary CV, one PDF per language
python3 export_cv.py hungary.html CV-en --lang en
python3 export_cv.py hungary.html CV-zh --lang zh

# Taiwan CV
python3 export_cv.py taiwan.html CV-taiwan

# Specify input file
python3 export_cv.py index.html

# Specify input and output name (.pdf appended automatically if omitted)
python3 export_cv.py index.html CV.pdf
python3 export_cv.py index.html resume
```

### 3. Run Validation
To run the automated validation suite, which checks DOM selectors, tests local asset loading, and performs a smoke test on the PDF export:
```bash
python3 validate_cv.py --input hungary.html
python3 validate_cv.py --input taiwan.html
```
To run only the PDF/print validation:
```bash
python3 validate_cv.py --print-only
```
