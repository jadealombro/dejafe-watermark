# Watermark by Déjàfè

A free, open source tool for watermarking copies of your ID and other private documents before you send them, like a passport scan for a bank or a landlord.

**Use it at [watermark.dejafe.dev](https://watermark.dejafe.dev)**

Add photos, screenshots or PDFs, type who the copy is for (for example "For ABC Bank, identity check only, 30 Nov 2026"), and the text repeats across every page in wavy or straight diagonal lines. Save each file as a JPG, PNG or PDF, or combine them all into one PDF.

## Your files stay on your device

Everything happens in your browser. Nothing is uploaded, because the page has no way to send anything. Its Content Security Policy allows no network connections at all (`connect-src 'none'`), and the PDF reader and its image decoders are built into the page.

Saved files are new images made from the preview, so hidden details in the originals aren't carried over. A photo's EXIF, XMP and comments (location, camera, date taken) and a PDF's author, title, comments, form fields and attachments are all left out. Saved PDFs have no document info at all. Anything visible in the picture itself, like a date printed on a photo, stays.

Nothing you add is kept. The page only remembers your style choices (sliders, colour and format) in your browser's local storage. The watermark text is never saved, because it often names a person or a bank. There are no cookies, ads, analytics or trackers.

Because the code is open, you don't have to take this on trust. Everything that runs is in [`src/watermark.src.html`](src/watermark.src.html), plus the open source libraries listed below.

## Use it offline

The whole tool is one self-contained HTML file. Download [`public/index.html`](public/index.html), open it in Chrome or Safari, and it works without an internet connection.

## How it works

- Photos are decoded by the browser. PDFs are read with Mozilla's [pdf.js](https://github.com/mozilla/pdf.js) and drawn page by page.
- Each page is drawn on a canvas. The text is laid out in offset rows at your angle, letter by letter along a wave if you choose wavy lines, on a see-through layer that's then blended over the page at your opacity.
- JPG and PNG files come straight from the canvas. PDFs are written by the tool itself, one image per page, so the watermark is part of the pixels and can't be deleted as a separate layer. The text in a saved PDF is no longer selectable, which is on purpose.
- Big batches are capped at 40 pages (10 on phones and tablets) so the browser doesn't run out of memory.

**A watermark isn't foolproof.** It makes a copy harder to reuse, but someone with image editing skills could still remove or cover it. The tool is provided as is and you use it at your own risk. Check each saved file before you send it, and only share documents where they're truly needed.

## Building

The source is `src/watermark.src.html`. `build.py` builds it into one self-contained page, with the fonts, logo, licence texts and pdf.js built in as base64:

```bash
python3 build.py
```

It needs only Python 3, with no packages. It writes `public/index.html` (the deployed page) and `watermark.html` (a local copy, not tracked in git).

| Path | What it is |
| --- | --- |
| `src/watermark.src.html` | The tool's HTML, CSS and JavaScript. Edit this. |
| `build.py` | Builds the source and `vendor/` into one page. |
| `public/index.html` | The built tool. Don't edit it by hand. |
| `public/_headers` | Security headers, read by Cloudflare when it serves `public/`. |
| `public/og-image.png` | The social share image (1200 x 630). |
| `public/robots.txt`, `public/sitemap.xml` | For search engines. |
| `share/og-image.html` | Source of the share image. `share/render.sh` renders it with headless Chrome; then run `build.py` so the page links the new version. |
| `vendor/pdfjs/` | The parts of pdf.js the tool uses, with their licences. `VERSION.txt` records the version and its npm integrity hash. |
| `vendor/fonts/` | Host Grotesk, with its licence. |
| `wrangler.jsonc` | Settings for the Cloudflare Worker: its name and that it serves `public/`. |
| `vendor/brand/` | The Déjàfè logo and favicon (not open source, see below). |

## Deploying

It's served by a Cloudflare Worker that publishes `public/` as static assets, deployed from `main` with no build command, so only the built page, its share image, `robots.txt`, the sitemap and the headers are published.

Other branches get a preview copy at their own `workers.dev` address, which Cloudflare builds with `wrangler preview`. That command needs `wrangler.jsonc` and its `previews` block, even though the block is empty. Preview copies are marked noindex in `public/_headers`.

## Keeping pdf.js up to date

pdf.js reads files that can come from anywhere, so it's the one part that needs regular security upkeep. pdf.js is copied in rather than installed with npm, so update it by hand every few months, or when a pdf.js security advisory comes out:

1. Check the latest version with `npm view pdfjs-dist version`.
2. Download that version's package, check it against the `dist.integrity` hash from `npm view`, and copy `build/pdf.min.mjs`, `build/pdf.worker.min.mjs`, `wasm/openjpeg.wasm`, `wasm/jbig2.wasm` and the licence files into `vendor/pdfjs/`.
3. Update `VERSION.txt`, run `python3 build.py`, and test with a text PDF and a scanned PDF.

The tool never runs scripts inside PDFs. pdf.js scripting and XFA forms are off, and so is `eval`.

## Licence

The tool's own code is released under the [MIT License](LICENSE).

It includes these open source projects under their own licences, which are also shown in full in the tool's "Credits and licences" dialog:

- [pdf.js](https://github.com/mozilla/pdf.js) by Mozilla, Apache License 2.0, with its JBIG2 and OpenJPEG decoders (BSD licences)
- [Host Grotesk](https://github.com/Element-Type/HostGrotesk) by Element Type, SIL Open Font License 1.1

The Déjàfè name, logo and favicon are not covered by the MIT License. If you publish your own version, please use your own name and branding.

## Contact

Questions or a security concern? Write to [hello@dejafe.dev](mailto:hello@dejafe.dev).

Made by [Déjàfè](https://dejafe.dev/en/) in Montréal.
