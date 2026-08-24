# Shakespeare Tempest Playground

This folder contains a first-pass CSV for a line-by-line modern-English reading aid for Shakespeare's *The Tempest*.

## Files

- `tempest_modern_english.csv` - main output dataset.
- `tempest-sefaria-inspired-reader.html` - standalone offline reader page generated from the CSV.
- `tempest-gutenberg-1540.txt` - Project Gutenberg source text used as the public-domain base.
- `build_tempest_csv.py` - reproducible parser/translation builder.
- `build_static_reader.py` - generates the standalone HTML reader from the CSV.
- `tempest_rows.json` - checkpoint/intermediate translation data used by the builder.
- `source-inventory.md` - notes on possible source texts, modern translations, and glossary resources.

## CSV Columns

- `ref` - stable row reference: `act.scene.row`, for example `1.2.047`. The epilogue uses `5.E.row`.
- `shakespearean_line` - readable source chunk from the Gutenberg text.
- `modern_english_translation` - generated modern-English rendering.

## Notes

The source text is Project Gutenberg ebook 1540. The row division is not original folio line numbering; it is a readable chunking of speeches and stage directions for study/playground use.

The modern-English column is an original machine-generated first pass, not copied from commercial side-by-side translations. It should be reviewed before being treated as a polished scholarly edition.

## Offline Reader

Open `tempest-sefaria-inspired-reader.html` directly in a browser. It does not require a local server or network access.

The reader includes:

- source / translation / both toggle
- stacked and side-by-side layouts
- font-size controls
- act/scene jump menu
- localStorage persistence for display settings and last reading position
