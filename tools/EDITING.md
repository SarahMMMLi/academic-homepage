# Editing this website

The website works offline. Open `index.html` from the project directory. Links to original papers, videos and outside websites need an internet connection. GitHub Pages serves the static site from the root of the main branch. Rebuild the website before committing source changes. The site uses no tracking or external fonts.

## Sources

- `data/papers.json` supplies the problem, idea, reading guide, source and figure descriptions for the website and GitHub overview. IDs follow the enclosed CV and may have gaps. Update all cross-links if the CV order changes.
- On the Papers tab, `featured` keeps EquaCert first. Other entries sort newest first by `date` (YYYY-MM). Use the proceedings publication month or journal issue month. For a preprint, use the first arXiv submission. Set `date_kind` to `proceedings`, `journal`, or `preprint` accordingly. Keep the conference year in `venue` even if it differs from the publication year.
- `tools/layout.html` contains the homepage, research contributions and navigation. The presentation lists are in `data/talks.html` and `data/posters.html`.
- `assets/originals` holds the 3200 × 1600 PNGs. The matching lossless WebP files in `assets/preview` load on demand.
- Each diagram is adapted from its paper. Check the figure or equation, source page, caption, and alt text against the original before publication.
- The CV link opens `cv.html`. Only “Download PDF” retrieves `assets/Sarah-Meng-Li-CV.pdf`. After replacing the PDF, run the usual build with Python package `pypdf`, Poppler (`pdftotext` and `pdftoppm`), and `cwebp` installed. Commit the PDF, `cv.html`, and `assets/cv/` together. The build reuses the rendered pages when the PDF is unchanged. Run `python3 tools/cv.py` to force a fresh render. The presentation list distinguishes upcoming invitations from past talks.

## Rebuild

Run the following from the project root using Python 3.10 or later.

- `python3 tools/build.py` rebuilds the website and GitHub overview.
- `python3 tools/check.py` validates references and counts. JavaScript syntax checking uses Node.js or JavaScriptCore if available.
- `python3 tools/preview.py /tmp/Sarah-Meng-Li-Research.html` creates a standalone HTML preview with the CV, original paper links and all full-size WebP previews.

## About and icons

Edit `data/about.json` to update the short biography and profile links in both the website and README. The website icon appears only in the README. On the homepage the main navigation provides the Beyond Research link. The GitHub, YouTube, X, LinkedIn and Google Scholar marks use [Simple Icons 11.15.0](https://github.com/simple-icons/simple-icons/tree/11.15.0) paths with custom colours. The envelope and globe are local line drawings. No external icon service or font is required.

## Paper search

The Papers tab filters locally in both the illustrated and compact views. Each word must match within a paper, and the topic buttons narrow the results. Search a CV number such as `[9]`, an arXiv ID or URL, a full name, a venue, a year, or a resource label. **Esc** clears the text and keeps the selected topic.

Edit the appropriate record in `data/papers.json` and rebuild. Keep `author_names` in citation order and use `keywords` for alternative names and terms. Add resources to `links` with a descriptive `label` and an `href`. Add optional `keywords` to a link for synonyms such as `software source code`. GitHub repository links and arXiv identifiers are indexed automatically. Only links listed on a paper are indexed. Search never contacts GitHub or another service.

To check the interface after editing `tools/paper-search.js`, try `QPL 2026` across the four topics, `NISQ` (papers 4, 10 and 12), `SpiderCat slides`, `Poor`, and `GitHub`. Confirm that clearing restores all papers in the selected topic, Back restores a search after a visit to Talks, and a fresh direct paper link opens even after a search with no matches.
