# The Tempest Source Inventory

## Goal

Build a CSV/playground dataset with one row per line, likely including:

- act
- scene
- line number or through-line number
- speaker
- original text
- modern English rendering
- difficult vocabulary / glosses
- optional tagged original text with inline gloss markers

## Best Sources For The Original Text

### Folger Digital Texts

- URL: https://www.folger.edu/explore/shakespeares-works/the-tempest/read/
- Download repository: https://www.folgerdigitaltexts.org/download/xml.html
- Formats: HTML, TXT, XML, TEI Simple XML, DOC, PDF.
- Strengths: High-quality modern-spelling scholarly edition; structured XML has acts, scenes, speeches, speakers, and stage directions.
- License: Folger Digital Texts are CC BY-NC 3.0. Good for noncommercial remix/data work with attribution; not suitable for commercial use without permission.
- Notes: Folger says the edition is based directly on the 1623 First Folio, with modernized spelling and punctuation.

### Project Gutenberg

- Ebook 1540: https://www.gutenberg.org/ebooks/1540
- Ebook 23042, Cambridge 1863 edition with notes: https://www.gutenberg.org/ebooks/23042
- Strengths: Public domain in the USA; easy plain text/HTML downloads; minimal licensing friction.
- Weaknesses: Less semantically structured than Folger XML; may require more parsing cleanup.
- Notes: Ebook 23042 includes endnotes and textual notes, which may help with vocabulary/context but are not a clean line-by-line modern translation.

### MIT Shakespeare

- URL: https://shakespeare.mit.edu/works.html
- Strengths: HTML versions of the plays are stated to be public domain; simple web structure.
- Weaknesses: Older Moby Shakespeare base text; less editorially current; parsing structure is HTML-oriented.

### Wikisource

- URL: https://en.wikisource.org/wiki/Tempest_(Shakespeare)
- Strengths: Lists multiple public-domain editions, including First Folio, Johnson, Yale, Arden 1st/2nd, Oxford, etc.
- Weaknesses: Edition consistency varies; exports/parsing may require more care.
- Notes: Useful if we want a public-domain annotated edition with glossary/index, such as Yale 1918.

### Internet Shakespeare Editions

- Modern text: https://internetshakespeare.uvic.ca/doc/Tmp_M/index.html
- Complete text: https://internetshakespeare.uvic.ca/doc/Tmp_M/complete/index.html
- Strengths: Peer reviewed; includes modern text and Folio transcription.
- License: Freely usable for educational, nonprofit purposes; other uses require contacting the editor.
- Notes: Useful reference, but Folger XML or Gutenberg may be better as the dataset base.

### Open Source Shakespeare

- URL: https://www.opensourceshakespeare.org/views/plays/characters/charlines.php?CharID=xxx&WorkID=tempest&cues=0
- Strengths: Already exposes act, scene, line views and speech/stage-direction rows.
- License: Shakespeare texts are public domain; OSS database/concordance/related data are CC BY-NC 4.0.
- Notes: Useful for comparing line numbering and extracting metadata, though relying on their database may impose noncommercial attribution requirements.

## Modern English Translation Sources

### LitCharts Shakescleare

- Index: https://www.litcharts.com/shakescleare/shakespeare-translations
- Example Tempest scene: https://www.litcharts.com/shakescleare/shakespeare-translations/the-tempest/act-2-scene-1
- Strengths: Existing line-by-line side-by-side original and modern English translation.
- License/caution: Contemporary copyrighted content. Good as a research reference, not safe to copy wholesale into our CSV.

### NoSweatShakespeare

- URL: https://nosweatshakespeare.com/plays/modern-tempest/
- Strengths: Free scene-by-scene modern English version.
- Weaknesses: Prose/story-style modern translation rather than strict one-line-to-one-line dataset.
- License/caution: Contemporary copyrighted content. Use for reference, not wholesale reuse.

### Morgan D. Rosenberg / Algora Publishing

- NNELS listing: https://nnels.ca/items/shakespeares-tempest-modern-english-translation
- Strengths: Described as a line-by-line modern English translation with one-to-one correspondence to the original.
- Weaknesses: Book access/licensing, not an open dataset.
- License/caution: Published 2013, copyrighted.

## Vocabulary And Gloss Sources

### Shakespeare's Words

- Play page: https://www.shakespeareswords.com/Public/Play.aspx?WorkId=12
- Definitions page: https://www.shakespeareswords.com/Public/Play.aspx?Content=Definitions&WorkId=12
- Strengths: Excellent line-attached glossary. The play page exposes original, modernized text, definitions, and line references.
- Weaknesses: Free page-view limit; copyrighted database by David Crystal and Ben Crystal.
- Use: Reference for selecting hard words and understanding senses; do not bulk-copy definitions unless license/permission is clear.

### Public-domain annotated editions

- Yale 1918 on Wikisource: https://en.wikisource.org/wiki/Tempest_(1918)_Yale
- Project Gutenberg Cambridge 1863 with notes: https://www.gutenberg.org/ebooks/23042
- Internet Archive / Wikimedia scans, e.g. 1914 Neilson: https://commons.wikimedia.org/wiki/File:Shakespeare%27s_The_tempest_(IA_shakespearestemp01shak).pdf
- Strengths: Public-domain notes, glossaries, and indexes can be mined or transcribed with much lower copyright risk.
- Weaknesses: Notes often apply to phrases/lines rather than every difficult word; OCR cleanup may be needed.

## Practical Recommendation

Use Folger XML as the clean structural base if the project is noncommercial. Use Project Gutenberg/MIT/Wikisource if we want the safest public-domain base.

For the modern English column, generate our own paraphrase line by line rather than copying Shakescleare/NoSweatShakespeare/Algora. Use public-domain notes and Shakespeare's Words as references for accuracy, while keeping our wording original.

For hard vocabulary, prefer public-domain annotated editions for seed glosses, then manually/algorithmically normalize into a controlled glossary. Store inline tags separately from display text, for example:

```csv
act,scene,line_id,speaker,original,modern,glosses,tagged_original
1,1,3,SHIPMASTER,"Good. Speak to th' mariners. Fall to't yarely...","Good. Tell the sailors to get to work quickly...","yarely=quickly; mariners=sailors","Good. Speak to th' mariners. Fall to't <gloss word=\"yarely\">yarely</gloss>..."
```
