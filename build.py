#!/usr/bin/env python3
"""Builds the Watermark tool from src/watermark.src.html and the files in vendor/.

The result is one self-contained page (font, logo, licences and pdf.js built in)
that works offline. It is written twice:

    watermark.html      to open straight from Finder
    public/index.html   the copy Cloudflare Pages serves at watermark.dejafe.dev

Run it after editing the source:

    python3 build.py
"""
import base64
import hashlib
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
VENDOR = ROOT / "vendor"

FILES = {
    # the dejafe.dev fonts, copied from the site's assets/fonts
    "@@SANS_LATIN@@": "fonts/host-grotesk-latin.woff2",
    "@@SANS_LATIN_EXT@@": "fonts/host-grotesk-latin-ext.woff2",
    "@@FANCY_LATIN@@": "fonts/cormorant-garamond-italic-latin.woff2",
    "@@PDFJS_LIB@@": "pdfjs/pdf.min.mjs",
    "@@PDFJS_WORKER@@": "pdfjs/pdf.worker.min.mjs",
    "@@WASM_OPENJPEG@@": "pdfjs/openjpeg.wasm",
    "@@WASM_JBIG2@@": "pdfjs/jbig2.wasm",
    "@@FAVICON@@": "brand/favicon.svg",
    "@@LOGO@@": "brand/logo-on-white.svg",
}

# Shown in full in the page's "Credits and licences" dialog, as the licences ask.
LICENSES = [
    ("Host Grotesk", "font by Element Type, SIL Open Font License 1.1", "fonts/OFL-host-grotesk.txt"),
    ("Cormorant Garamond", "font by Christian Thalmann, SIL Open Font License 1.1", "fonts/OFL-cormorant-garamond.txt"),
    ("pdf.js", "PDF reader by Mozilla, Apache License 2.0", "pdfjs/LICENSE"),
    ("pdf.js JBIG2 decoder", "by Mozilla", "pdfjs/LICENSE_PDFJS_JBIG2"),
    ("PDFium JBIG2", "used by the JBIG2 decoder, BSD licence", "pdfjs/LICENSE_JBIG2"),
    ("pdf.js OpenJPEG decoder", "by Mozilla", "pdfjs/LICENSE_PDFJS_OPENJPEG"),
    ("OpenJPEG", "used by the OpenJPEG decoder, BSD 2-clause licence", "pdfjs/LICENSE_OPENJPEG"),
]

page = (ROOT / "src" / "watermark.src.html").read_text(encoding="utf-8")
for key, rel in FILES.items():
    if key not in page:
        raise SystemExit(f"Placeholder {key} is missing from the source")
    page = page.replace(key, base64.b64encode((VENDOR / rel).read_bytes()).decode("ascii"))

blocks = []
for name, about, rel in LICENSES:
    text = html.escape((VENDOR / rel).read_text(encoding="utf-8").strip())
    blocks.append(f"    <details><summary>{html.escape(name)} <span>{html.escape(about)}</span></summary><pre>{text}</pre></details>")
if "@@LICENSES@@" not in page:
    raise SystemExit("Placeholder @@LICENSES@@ is missing from the source")
page = page.replace("@@LICENSES@@", "\n".join(blocks))

# The share image is linked with ?v= (its SHA-1), so a new image isn't hidden by caches.
# Render it with share/render.sh before building.
og = ROOT / "public" / "og-image.png"
if "@@OG_VERSION@@" in page:
    if not og.exists():
        raise SystemExit("public/og-image.png is missing. Run share/render.sh first.")
    page = page.replace("@@OG_VERSION@@", hashlib.sha1(og.read_bytes()).hexdigest()[:8])

for out in (ROOT / "watermark.html", ROOT / "public" / "index.html"):
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
print(f"Built watermark.html and public/index.html ({len(page.encode()) / 1024 / 1024:.1f} MB)")
