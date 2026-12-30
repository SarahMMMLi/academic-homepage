# Editing this website

The website works offline. Open `index.html` from the project directory. Links to original papers, videos and outside websites need an internet connection. GitHub Pages serves the static site from the root of the main branch. Rebuild the website before committing source changes. The site uses no tracking or external fonts.

## Sources

- `data/papers.json` supplies the problem, idea, reading guide, source and figure descriptions for the website, GitHub overview and printable pages. IDs follow the enclosed CV. Update all cross-links if the CV order changes.
- `tools/layout.html` contains the homepage, research contributions and navigation. The presentation lists are in `data/talks.html` and `data/posters.html`.
- `assets/originals` holds the original 1774 × 887 PNGs. The full-size WebP previews load on demand. The cover has a separate full-resolution PNG.
- The illustrations were generated with OpenAI image generation. The original art briefs are in `tools/art-briefs.json`. These scenes are analogies. Mathematical definitions and statements are typeset separately.
- The CV lives in `assets/Sarah-Meng-Li-CV.pdf`. The presentation list distinguishes upcoming invitations from past talks.

## Rebuild

Run the following from the project root using Python 3.10 or later.

- `python3 tools/build.py` rebuilds the website and GitHub overview.
- `python3 tools/build.py --pdf` also rebuilds the combined and individual PDF sheets with Typst 0.14.2. The layout uses Avenir Next and Iowan Old Style on macOS, with fallback fonts on other systems. On macOS, sips encodes full-size JPEG copies at quality 97 for compact PDFs. The PNG originals remain unchanged.
- `python3 tools/build.py --pdf --lossless` embeds the original PNG artwork for archival printing. Both builds place the illustrations at 300 ppi.
- `python3 tools/check.py` validates references and counts. PDF validation uses Poppler. JavaScript syntax checking uses Node.js or JavaScriptCore if available.
- `python3 tools/preview.py /tmp/Sarah-Meng-Li-Research.html` creates a standalone HTML preview with the CV, original paper links and all full-size WebP previews. The complete website includes the original PNGs and separate PDF sheets.

## About and icons

Edit `data/about.json` to update the short biography and profile links in both the website and README. The GitHub, YouTube, X, LinkedIn and Google Scholar marks use [Simple Icons 11.15.0](https://github.com/simple-icons/simple-icons/tree/11.15.0) paths with custom colours. The envelope and globe are local line drawings. No external icon service or font is required.
