# Principal Systems website archive

This is a historical copy of the Principal Systems marketing site for warehouse management, supply chain and stock traceability software. It preserves the product pages and case-study PDFs; it is not a live company website or support channel.

## Build and preview

Requires Python 3.9 or newer. No packages, PHP server, database or credentials are needed.

```sh
python3 scripts/build.py
python3 -m http.server --bind 127.0.0.1 --directory dist 8000
```

Visit <http://127.0.0.1:8000/> and open **Case studies** to check the PDF downloads. The build requires a new output directory so that stale files can't be published accidentally. For another build, move the old output aside or choose another directory with `--output path/to/new-directory`.

Run the checks with:

```sh
python3 -m unittest discover -s tests -v
```

## Deployment

Deploy only the contents of the generated `dist/` directory to a static host over HTTPS. Do not publish the repository root or `public_html/` directly: the snapshot contains historical visitor reports and an obsolete PHP mail form. Replace the previous deployment instead of uploading over it, so files omitted by the build do not remain accessible. Enable the hosting platform's standard response security headers, including `X-Content-Type-Options: nosniff` and a suitable `Referrer-Policy`. If adding a Content Security Policy, account for retained inline scripts and styles on legacy detail pages.

The archive preserves `/index.htm`, `/downloads.htm` and `/downloadzone.htm` alongside the standard root entry point. Downloads link directly to the original public PDFs without collecting visitor details. The old sitemap is deliberately not deployed because it names a historical host; generate a new one for the actual deployment URL if needed. Before publication, confirm that you have permission to publish the original material and verify any historical contact and third-party links you intend visitors to use.

## Repository layout

| Path | Contents |
| --- | --- |
| `site/` | Responsive, keyboard-accessible homepage and download catalog |
| `public_html/` | Original HTML, browser scripts, images and case-study PDFs, plus non-publishable backup material |
| `scripts/build.py` | Static packaging, filtering and targeted legacy link repairs |
| `tests/` | Publication checks for entry points, local links and excluded files |

The build keeps legacy detail pages and their existing URLs, but removes their retired analytics loader and fixes several broken navigation targets. Those pages still use their original fixed-width layout and menu styling.

## Documentation

- Wiki seed (to be published to the GitHub wiki): [wiki/Home.md](wiki/Home.md); once published: https://github.com/sumoward/pslwebsite/wiki
- Contributing: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security: [SECURITY.md](SECURITY.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Licence

No open-source licence is granted for this historical archive; the original site content remains the property of its respective owners. See the deployment notes above before publishing any of it.
