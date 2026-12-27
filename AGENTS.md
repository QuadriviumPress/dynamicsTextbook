# AGENTS.md

## Standard

This book follows the [QuadriviumPress MyST baseline](https://github.com/QuadriviumPress/bindery/blob/main/doc/myst-baseline.md) and the [presentation skill](https://github.com/QuadriviumPress/bindery/blob/main/skills/quadrivium-myst-presentation/SKILL.md).

## Commands

```bash
npm run start
npm run build
npm run verify
npm run check
npm run extract
```

`npm run check` is the production-equivalent verification and HTML build.

## Intentional differences

- `verify` runs `python3 scripts/verify_book.py`.
- `extract` (`python3 scripts/convert_pdf.py`) rebuilds Markdown from the source PDF. It is not part of `check`.
- Front matter, chapters, and back matter are split across `front/`, `chapters/`, `back/`, and `appendices/`.

## Presentation gap

Learning objectives use `{note}` and key takeaways and important equations use `{important}`. Worked examples use `{prf:example}` with visible solutions. Each `{exercise}` links to its answer in Appendix C. Preserve source numbers and the return links. After PDF extraction run `python3 scripts/link_references.py` to restore labels and callouts.

## Search

Appendix C and the provenance page stay in the contents and are excluded from
site search. Both `build` and `check` run `scripts/check-site.mjs` to verify
the published pages and index. Preserve exercise and answer links.
