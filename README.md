# Second-Year Dynamics Textbook

Active-learning textbook for second-year dynamics (classical mechanics), maintained here by **Quadrivium Press**.

## Fork notice

This repository is a **fork and MyST web edition** of the second-year dynamics textbook originally developed at Queen’s University for PHYS 206 and published under the Open Source Textbook Project:

- **Upstream source:** OSTP/dynamicsTextbook (the GitHub repository is no longer published). This edition is maintained at [QuadriviumPress/dynamicsTextbook](https://github.com/QuadriviumPress/dynamicsTextbook).

The scientific content, chapter structure, teaching design, notebooks, and videos originate there. Quadrivium Press converted the book into editable MyST Markdown for web publication and continues development in this repository.

**Any errors introduced by conversion, editing, formatting, or later changes are ours alone.** Please do not attribute mistakes in this edition to the original authors.

## Acknowledgments

We are grateful to everyone who built the original open textbook and shared it under an open license. Special thanks to **Lance Schonberg**, **Sarah Sadavoy**, and the broader team who developed and improved this resource for students—your work made this edition possible.

We also acknowledge **Cora Sleegers** and the other contributors credited in the upstream project. Thank you for the care that went into the text, figures, notebooks, and instructional videos.

For a fuller account of this edition’s relationship to the source, see [provenance.md](provenance.md).

## What’s in this repository

- MyST Markdown chapters, front matter, and appendices
- Extracted figures and math assets for the web edition
- Conversion scripts and source maps under `scripts/` and `source/`
- [Historical conversion plan](https://github.com/QuadriviumPress/dynamicsTextbook/blob/c9579ca2d42ebfc1af1543072a779be7d0e13c2b/source/CONVERSION_PLAN.md)
- Original PDF editions under `tex/`
- Jupyter notebooks under `py_notebooks/`
- Video links in [video_links.md](video_links.md)

## Build

Use Node 26 and install the pinned MyST dependency locally:

```bash
npm install
npm run start          # live preview
npm run verify         # conversion and structural checks
npm run build          # static site in _build/html/
npm run check          # verify and build
```

Use `npm ci` when you need an exact reproducible installation.

## License

The textbook content follows the upstream licensing intent as **[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)**: materials may be used, shared, and adapted with credit, and not for commercial purposes.

- Jupyter notebooks: **CC0** (as stated by the upstream project)
- Videos: **[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)**; video credits to Lance Schonberg and Sarah Sadavoy

Please retain credit to the original authors when you reuse or adapt this work.

## Individual chapter PDFs

With the full PDF in `exports/` (from `npm run build:pdf` or the Exports
artifact), run the following in a Python virtual environment before building
the site.

```sh
python3 -m pip install PyMuPDF==1.26.7 PyYAML==6.0.3
npm run build:chapters
npm run build
```

Each chapter keeps the book's printed page numbers and includes its attribution
page. Pages deployment runs the extraction automatically when a compatible
book PDF is available.
