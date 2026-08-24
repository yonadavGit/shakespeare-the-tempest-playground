# Sefaria-Style Static Reader Feasibility

## Short Answer

Yes, it is feasible to turn `tempest_modern_english.csv` into a static, phone-friendly HTML file that reads like Sefaria's bilingual reader.

The right approach is to emulate Sefaria's reader layout and interaction pattern, not to reuse Sefaria's full JavaScript application.

## What Sefaria Does

Sefaria's current reader is a React app. The server renders an initial reader shell and embeds initial panel data. The browser then loads a large client bundle and hydrates the reader.

The relevant reader concepts are:

- language mode: source only, translation only, or bilingual
- bilingual layout: stacked, source/primary on one side, or translation on one side
- segment rows with stable refs
- a display settings menu for language, layout, and font size

In the local repo:

- `static/js/ReaderApp.jsx` defaults reader settings to `language: "bilingual"` and `biLayout: "stacked"`.
- `static/js/ReaderDisplayOptionsMenu.jsx` renders source/translation toggles, layout controls, and font-size controls.
- `static/js/LayoutButtons.jsx` selects layout options based on whether the two texts have the same or different directions.
- `static/js/TextRange.jsx` maps text data into segment rows.
- `static/js/TextRange.jsx`'s `TextSegment` renders each segment with `data-ref`, optional segment number, and source/translation spans.

Sefaria's public help page documents the same user-level model: Source, Translation, Source with Translation, and bilingual layouts including stacked and side-by-side.

## How This Maps To The Tempest CSV

Our CSV already has the right data model:

```csv
ref,shakespearean_line,modern_english_translation
1.1.003,MASTER: Boatswain!,MASTER: Boatswain!
```

For a static reader:

- `ref` becomes `data-ref` and a small visible/optional locator.
- `shakespearean_line` becomes the source side.
- `modern_english_translation` becomes the translation side.

Because both texts are left-to-right English, the app does not need Hebrew/RTL handling. The useful layouts are:

- `stacked`: source above translation; best mobile default.
- `side-by-side`: source left, translation right; good desktop option.
- `source`: source only.
- `translation`: translation only.

## Recommended Static Architecture

Build one standalone file:

- `tempest-sefaria-inspired-reader.html`
- embedded CSS
- embedded JavaScript
- embedded JSON data generated from the CSV

No network requirement, no build step, and it can be opened directly on a phone if transferred as a file or served locally.

DOM shape:

```html
<article class="reader mode-bilingual layout-stacked">
  <section class="segment" data-ref="1.1.003">
    <div class="ref">1.1.003</div>
    <div class="source">MASTER: Boatswain!</div>
    <div class="translation">MASTER: Boatswain!</div>
  </section>
</article>
```

Core interactions:

- segmented feed scroll
- sticky top toolbar with title, display-mode toggle, layout toggle, and font-size buttons
- tap segment to highlight/copy ref
- optional progress indicator by act/scene
- optional "jump to act/scene" menu
- localStorage persistence for mode, layout, font size, and last read position

## Feasibility Notes

This is straightforward because the CSV is only 1,202 rows. Rendering all rows at once is fine on modern mobile browsers if the DOM is lean. If we later add glossary popovers, notes, search, or audio, virtualization may become useful, but it is not necessary for the first version.

The main design decision is whether mobile should show each row as:

- source paragraph then smaller/lighter translation beneath it, like Sefaria stacked mode, or
- source and translation as equal-weight paired blocks.

I recommend source-first stacked on mobile, with translation slightly smaller and a little more muted.

## Caveat

Sefaria's code is GPL-3.0 in the local repo. We can study behavior and write our own small implementation, but copying substantial Sefaria source/CSS into this project would bring licensing obligations. For this playground, a clean-room small static reader is the pragmatic path.
