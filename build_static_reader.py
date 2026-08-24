#!/usr/bin/env python3
import csv
import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "tempest_modern_english.csv"
OUT_PATH = ROOT / "tempest-sefaria-inspired-reader.html"


def load_rows():
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_html(rows):
    data_json = json.dumps(rows, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#18345d">
  <title>The Tempest Reader</title>
  <style>
    :root {{
      --bg: #fff;
      --paper: #fff;
      --ink: #111;
      --muted: #777;
      --rule: #e2e2e2;
      --sefaria-blue: #18345d;
      --tanakh-teal: #007c83;
      --accent: #007c83;
      --source-size: 1.48rem;
      --translation-size: 1.36rem;
    }}

    * {{ box-sizing: border-box; }}

    html {{
      min-height: 100%;
      background: var(--paper);
      color: var(--ink);
      font-family: Arial, Helvetica, sans-serif;
    }}

    body {{
      margin: 0;
      min-height: 100%;
      background: var(--paper);
      overflow-x: hidden;
    }}

    button, select {{
      font: inherit;
    }}

    .readerApp {{
      min-height: 100vh;
      background: var(--paper);
    }}

    .header {{
      position: sticky;
      top: 0;
      z-index: 30;
      background: #fff;
      border-bottom: 0;
      padding: env(safe-area-inset-top) 0 0;
    }}

    .headerInner {{
      display: flex;
      align-items: center;
      justify-content: stretch;
      height: 76px;
      width: 100%;
      margin: 0;
      padding: 0 27px;
      gap: 34px;
    }}

    .home {{
      color: var(--sefaria-blue);
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 1.55rem;
      font-weight: 600;
      text-decoration: none;
      letter-spacing: -0.02em;
      white-space: nowrap;
    }}

    .logoMark {{
      width: 25px;
      height: 28px;
      border: 5px solid var(--sefaria-blue);
      border-top-width: 4px;
      border-radius: 44% 44% 52% 52%;
      display: inline-block;
    }}

    .textLinks {{
      display: flex;
      gap: 36px;
      font-size: 1.25rem;
      font-weight: 700;
      color: #666;
      margin-right: auto;
    }}

    .textLinks a {{
      color: #333;
      text-decoration: none;
    }}

    .headerTools {{
      display: flex;
      align-items: center;
      gap: 22px;
      color: #666;
      font-size: 1.35rem;
    }}

    .searchBox {{
      display: flex;
      align-items: center;
      gap: 9px;
      width: 345px;
      height: 42px;
      padding: 0 13px;
      border-radius: 22px;
      background: #eee;
      color: #777;
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.22rem;
    }}

    .searchIcon {{
      width: 18px;
      height: 18px;
      border: 4px solid #666;
      border-radius: 50%;
      position: relative;
      flex: 0 0 auto;
    }}

    .searchIcon::after {{
      content: "";
      position: absolute;
      width: 11px;
      height: 4px;
      right: -9px;
      bottom: -6px;
      background: #666;
      transform: rotate(45deg);
      border-radius: 2px;
    }}

    .toolIcon {{
      font-weight: 600;
      line-height: 1;
    }}

    .avatar {{
      display: grid;
      place-items: center;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: #777;
      color: #fff;
      font-size: 0.85rem;
      font-weight: 700;
    }}

    .readerPanel {{
      min-height: calc(100vh - 80px);
      background: var(--paper);
    }}

    .categoryColorLine {{
      height: 4px;
      background: var(--tanakh-teal);
    }}

    .readerControlsOuter {{
      position: sticky;
      top: calc(76px + env(safe-area-inset-top));
      z-index: 25;
      background: rgba(255, 255, 255, 0.98);
      border-bottom: 1px solid var(--rule);
      box-shadow: 0 1px 7px rgba(0, 0, 0, 0.06);
    }}

    .readerControlsInner {{
      display: grid;
      grid-template-columns: 280px minmax(0, 1fr) 280px;
      gap: 16px;
      align-items: center;
      width: min(1180px, 100%);
      min-height: 80px;
      margin: 0 auto;
      padding: 9px 18px;
    }}

    .readerTextToc {{
      min-width: 0;
      text-align: center;
    }}

    h1 {{
      margin: 0;
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.28rem;
      font-weight: 600;
      line-height: 1.18;
      color: #222;
    }}

    .readerTextVersion {{
      display: block;
      margin-top: 0.12rem;
      color: var(--muted);
      font-size: 0.78rem;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}

    .leftButtons,
    .rightButtons {{
      display: flex;
      align-items: center;
      gap: 14px;
      color: #666;
      font-size: 2rem;
    }}

    .rightButtons {{
      justify-content: flex-end;
    }}

    .closeButton {{
      font-size: 2.55rem;
      line-height: 1;
      font-weight: 300;
    }}

    .dedicationTitle {{
      color: #666;
      font-family: Arial, Helvetica, sans-serif;
      font-size: 0.78rem;
      font-weight: 400;
      line-height: 1.22;
      text-align: left;
    }}

    .dedicationTitle strong {{
      color: #444;
      font-weight: 700;
    }}

    .bookmarkIcon {{
      font-size: 2rem;
      line-height: 1;
      color: #777;
    }}

    .readerDropdownMenu {{
      position: relative;
    }}

    .readerOptionsTooltip {{
      display: grid;
      place-items: center;
      width: 34px;
      height: 38px;
      border: 0;
      background: transparent;
      color: #777;
      cursor: pointer;
      font-family: Georgia, "Times New Roman", serif;
      font-size: 2rem;
      font-weight: 400;
      list-style: none;
      user-select: none;
    }}

    .readerOptionsTooltip::-webkit-details-marker {{
      display: none;
    }}

    .texts-properties-menu {{
      position: absolute;
      top: 48px;
      right: 0;
      width: min(390px, calc(100vw - 24px));
      padding: 14px;
      border: 1px solid var(--rule);
      background: #fff;
      box-shadow: 0 2px 16px rgba(0, 0, 0, 0.18);
      font-family: Arial, Helvetica, sans-serif;
    }}

    .readerOptionsInline {{
      display: flex;
      flex-direction: column;
      align-items: stretch;
      justify-content: flex-start;
      gap: 8px;
    }}

    .optionLine {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}

    .optionLabel {{
      color: var(--muted);
      font-size: 0.82rem;
      white-space: nowrap;
    }}

    .show-source-translation-buttons,
    .layout-options {{
      display: inline-grid;
      grid-auto-flow: column;
      border: 1px solid var(--rule);
      overflow: hidden;
      background: #fff;
    }}

    .show-source-translation-buttons button,
    .layout-options button,
    .font-size-button {{
      border: 0;
      color: var(--ink);
      background: transparent;
      min-height: 36px;
      cursor: pointer;
    }}

    .show-source-translation-buttons button,
    .layout-options button {{
      padding: 0 0.62rem;
      border-right: 1px solid var(--rule);
      font-size: 0.86rem;
      white-space: nowrap;
    }}

    .show-source-translation-buttons button:last-child,
    .layout-options button:last-child {{
      border-right: 0;
    }}

    .show-source-translation-buttons button.active,
    .layout-options button.active {{
      background: var(--sefaria-blue);
      color: white;
    }}

    .font-size-button {{
      width: 36px;
      border: 1px solid var(--rule);
      background: #fff;
      font-weight: 700;
    }}

    .jump {{
      min-height: 36px;
      max-width: 150px;
      border: 1px solid var(--rule);
      background: #fff;
      color: var(--ink);
      padding: 0 0.45rem;
      font-size: 0.82rem;
    }}

    .readerContent {{
      font-size: 62.5%;
    }}

    .textColumn {{
      width: 100%;
    }}

    .textRange {{
      width: min(1080px, 100%);
      margin: 0 auto;
      padding: 40px 22px 100px;
      font-family: Georgia, "Times New Roman", serif;
    }}

    .textRange.layout-side {{
      width: min(1180px, 100%);
    }}

    .segment {{
      position: relative;
      display: grid;
      grid-template-columns: 46px minmax(0, 1fr) 42px;
      gap: 0 18px;
      padding: 28px 0 6px;
      border-bottom: 0;
      scroll-margin-top: 170px;
    }}

    .segment::before {{
      content: "•";
      grid-column: 1;
      grid-row: 1;
      color: #555;
      font-size: 1.55rem;
      line-height: 1.2;
      text-align: center;
    }}

    .ref {{
      grid-column: 3;
      grid-row: 1;
      color: var(--muted);
      font-family: Arial, Helvetica, sans-serif;
      font-size: 0.92rem;
      line-height: 1.35;
      padding-top: 0.3rem;
      font-variant-numeric: tabular-nums;
      overflow-wrap: anywhere;
      user-select: all;
    }}

    .contentSpan {{
      min-width: 0;
      overflow-wrap: anywhere;
    }}

    .source {{
      font-family: Georgia, "Times New Roman", serif;
      font-size: var(--source-size);
      line-height: 1.42;
      color: var(--ink);
      grid-column: 2;
    }}

    .translation {{
      grid-column: 2;
      margin-top: 0.9rem;
      font-family: Georgia, "Times New Roman", serif;
      color: #666;
      font-size: var(--translation-size);
      line-height: 1.58;
    }}

    .speaker {{
      color: inherit;
      font-family: inherit;
      font-size: 1em;
      font-weight: 700;
      letter-spacing: 0;
    }}

    .heading-row {{
      padding: 20px 0 14px;
      display: block;
      text-align: center;
    }}

    .heading-row .source {{
      color: var(--ink);
      font-family: Georgia, "Times New Roman", serif;
      font-weight: 700;
      font-size: 2rem;
    }}

    .heading-row .translation {{
      color: var(--muted);
      font-size: 1.15rem;
      margin-top: 0.45rem;
    }}

    .heading-row::before,
    .heading-row .ref {{
      display: none;
    }}

    .act-row {{
      padding-top: 0;
      padding-bottom: 28px;
    }}

    .act-row .source {{
      font-size: 2rem;
    }}

    .act-row .translation {{
      display: none;
    }}

    .act-row::after {{
      content: "";
      display: block;
      width: 52px;
      height: 5px;
      margin: 14px auto 0;
      background: #e5e5e5;
    }}

    .scene-row {{
      display: grid;
      text-align: left;
      padding-top: 10px;
      padding-bottom: 12px;
    }}

    .scene-row::before,
    .scene-row .ref {{
      display: none;
    }}

    .scene-row .source {{
      color: var(--accent);
      font-size: 1.35rem;
      grid-column: 2;
    }}

    .scene-row .translation {{
      display: none;
    }}

    .stage-row .source,
    .stage-row .translation {{
      color: var(--muted);
      font-style: italic;
    }}

    .mode-source .translation,
    .mode-translation .source {{
      display: none;
    }}

    .mode-source .segment,
    .mode-translation .segment {{
      grid-template-columns: 46px minmax(0, 1fr) 42px;
    }}

    .layout-side.mode-bilingual .segment {{
      grid-template-columns: 46px minmax(0, 1fr) minmax(0, 1fr) 42px;
      column-gap: 28px;
      align-items: start;
    }}

    .layout-side.mode-bilingual .ref {{
      grid-column: 4;
      grid-row: 1;
    }}

    .layout-side.mode-bilingual .source {{
      grid-column: 2;
    }}

    .layout-side.mode-bilingual .translation {{
      grid-column: 3;
      margin-top: 0;
      padding-left: 28px;
      border-left: 1px solid var(--rule);
    }}

    .resourcePanel {{
      position: fixed;
      top: calc(76px + env(safe-area-inset-top));
      right: 0;
      bottom: 0;
      z-index: 50;
      width: min(665px, 33vw);
      min-width: 420px;
      background: #fff;
      box-shadow: -2px 0 10px rgba(0, 0, 0, 0.08);
      transform: translateX(105%);
      transition: transform 180ms ease;
      overflow: hidden;
    }}

    .resourcePanel.open {{
      transform: translateX(0);
    }}

    .resourceHeader {{
      display: flex;
      align-items: center;
      justify-content: flex-start;
      gap: 12px;
      height: 82px;
      padding: 0 34px;
      background: #eee;
      color: #777;
      font-size: 1.6rem;
      box-shadow: 0 1px 5px rgba(0, 0, 0, 0.08);
    }}

    .resourceTitle {{
      display: flex;
      align-items: center;
      gap: 12px;
      font-weight: 300;
    }}

    .resourceBack {{
      border: 0;
      background: transparent;
      color: #777;
      cursor: pointer;
      font-size: 3.1rem;
      line-height: 1;
      font-weight: 700;
      padding: 0;
    }}

    .resourceClose,
    .resourceTool {{
      border: 0;
      background: transparent;
      color: #888;
      cursor: pointer;
      font-size: 1.9rem;
      line-height: 1;
      padding: 0;
    }}

    .resourceHeaderActions {{
      display: flex;
      gap: 24px;
      align-items: center;
      margin-left: auto;
    }}

    .resourceBody {{
      height: calc(100% - 82px);
      overflow: auto;
      padding: 58px 76px 90px;
      font-family: Georgia, "Times New Roman", serif;
    }}

    .resourceBody h2 {{
      margin: 0 0 26px;
      color: #666;
      font-family: Arial, Helvetica, sans-serif;
      font-size: 1.55rem;
      font-weight: 700;
    }}

    .resourceBody h3 {{
      margin: 34px 0 14px;
      font-size: 1.5rem;
      font-weight: 400;
    }}

    .chapterGrid {{
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 9px;
      margin-bottom: 34px;
    }}

    .chapterButton {{
      height: 68px;
      border: 0;
      background: #fbfbfb;
      color: #111;
      cursor: pointer;
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.75rem;
    }}

    .chapterButton.current {{
      background: var(--sefaria-blue);
      color: #fff;
    }}

    .tocList {{
      display: grid;
      gap: 8px;
    }}

    .tocButton {{
      border: 0;
      background: transparent;
      color: #111;
      cursor: pointer;
      padding: 8px 0;
      text-align: left;
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.25rem;
      line-height: 1.25;
    }}

    .tocButton.current {{
      color: var(--sefaria-blue);
      font-weight: 700;
    }}

    @media (max-width: 760px) {{
      .header {{
        display: none;
      }}

      .readerPanel {{
        min-height: 100vh;
      }}

      .readerControlsOuter {{
        top: 0;
      }}

      .readerControlsInner {{
        grid-template-columns: 106px minmax(0, 1fr) 74px;
        gap: 6px;
        min-height: 0;
        padding: 8px 14px 9px;
      }}

      .readerTextToc {{
        text-align: center;
      }}

      h1 {{
        font-size: 1.16rem;
      }}

      .readerTextVersion {{
        max-width: 150px;
        margin-left: auto;
        margin-right: auto;
        font-size: 0.78rem;
      }}

      .leftButtons {{
        justify-content: flex-start;
      }}

      .closeButton {{
        display: none;
      }}

      .dedicationTitle {{
        display: block;
        max-width: 106px;
        color: #666;
        font-size: 0.56rem;
        line-height: 1.08;
        letter-spacing: 0;
      }}

      .dedicationTitle strong {{
        display: block;
        color: #333;
        font-size: 0.62rem;
        line-height: 1.05;
      }}

      .rightButtons {{
        gap: 12px;
      }}

      .bookmarkIcon {{
        font-size: 2rem;
      }}

      .readerOptionsTooltip {{
        font-size: 2rem;
      }}

      .texts-properties-menu {{
        position: fixed;
        top: 58px;
        right: 10px;
        left: 10px;
        width: auto;
      }}

      .readerOptionsInline {{
        overflow-x: visible;
      }}

      .optionLine {{
        align-items: stretch;
        flex-direction: column;
        gap: 6px;
      }}

      .show-source-translation-buttons,
      .layout-options {{
        width: 100%;
      }}

      .show-source-translation-buttons button,
      .layout-options button {{
        min-width: 0;
      }}

      .show-source-translation-buttons button,
      .layout-options button {{
        padding: 0 0.55rem;
      }}

      .jump {{
        max-width: 132px;
      }}

      .textRange,
      .textRange.layout-side {{
        width: 100%;
        padding: 34px 18px 64px;
      }}

      .segment,
      .layout-side.mode-bilingual .segment {{
        grid-template-columns: 22px minmax(0, 1fr) 34px;
        column-gap: 8px;
        padding: 18px 0 10px;
        scroll-margin-top: 104px;
      }}

      .layout-side.mode-bilingual .ref {{
        grid-column: 3;
        grid-row: 1;
      }}

      .layout-side.mode-bilingual .source,
      .layout-side.mode-bilingual .translation {{
        grid-column: 2;
      }}

      .layout-side.mode-bilingual .translation {{
        margin-top: 0.28rem;
        padding-left: 0;
        border-left: 0;
      }}

      .ref {{
        font-size: 0.72rem;
        padding-top: 0.28rem;
      }}

      .segment::before {{
        font-size: 1.1rem;
        padding-top: 0.08rem;
      }}

      .source {{
        font-size: calc(var(--source-size) * 0.96);
        line-height: 1.36;
      }}

      .translation {{
        margin-top: 0.55rem;
        font-size: calc(var(--translation-size) * 0.92);
        line-height: 1.42;
      }}

      .act-row {{
        padding-bottom: 24px;
      }}

      .act-row .source {{
        font-size: 2.15rem;
        line-height: 1.15;
      }}

      .scene-row {{
        padding-top: 0;
        padding-bottom: 10px;
      }}

      .scene-row .source {{
        font-size: 1.08rem;
        line-height: 1.24;
      }}

      .resourcePanel {{
        top: 50vh;
        left: 0;
        right: 0;
        bottom: 0;
        width: auto;
        min-width: 0;
        transform: translateY(105%);
        box-shadow: 0 -2px 12px rgba(0, 0, 0, 0.12);
      }}

      .resourcePanel.open {{
        transform: translateY(0);
      }}

      .resourceHeader {{
        height: 64px;
        padding: 0 22px;
      }}

      .resourceTitle {{
        font-size: 1.35rem;
      }}

      .resourceBack {{
        font-size: 2.6rem;
      }}

      .resourceClose,
      .resourceTool {{
        font-size: 1.45rem;
      }}

      .resourceBody {{
        height: calc(100% - 64px);
        padding: 28px 38px 48px;
      }}

      .resourceBody h2 {{
        font-size: 1.18rem;
        margin-bottom: 16px;
      }}

      .chapterGrid {{
        grid-template-columns: repeat(5, minmax(0, 1fr));
        gap: 8px;
        margin-bottom: 24px;
      }}

      .chapterButton {{
        height: 48px;
        font-size: 1.35rem;
      }}

      .tocButton {{
        font-size: 1rem;
        padding: 6px 0;
      }}
    }}
  </style>
</head>
<body>
  <div id="s2">
    <div id="readerAppWrap">
      <div class="readerApp multiPanel interface-english">
        <header class="header" role="banner">
          <div class="headerInner">
            <a class="home" href="#" aria-label="Sefaria Library"><span class="logoMark"></span><span>Sefaria Library</span></a>
            <nav class="textLinks" aria-label="Primary navigation">
              <a href="#">Texts</a>
              <a href="#">Topics</a>
              <a href="#">Donate</a>
            </nav>
            <div class="headerTools" aria-hidden="true">
              <div class="searchBox"><span class="searchIcon"></span><span>Search</span></div>
              <span class="toolIcon">?</span>
              <span class="toolIcon">♡</span>
              <span class="toolIcon">⠿</span>
              <span class="avatar">YL</span>
            </div>
          </div>
        </header>
        <main id="main" role="main">
          <div class="panelContainer">
            <div class="readerPanel serif bilingual stacked light" role="region" id="panel-0">
              <div class="readerControlsOuter">
                <div class="categoryColorLine"></div>
                <header class="readerControls fullPanel">
                  <div class="readerControlsInner">
                    <div class="leftButtons" aria-hidden="true">
                      <span class="closeButton">×</span>
                      <span class="dedicationTitle">Dedicated to <strong>&quot;In What Capacity&quot; Group and its affiliates</strong></span>
                    </div>
                    <div class="readerTextToc">
                      <h1>The Tempest</h1>
                      <span class="readerTextVersion" id="status">Source with Translation · Stacked</span>
                    </div>
                    <div class="rightButtons">
                      <span class="bookmarkIcon" aria-hidden="true">♡</span>
                      <details class="readerDropdownMenu">
                        <summary class="readerOptionsTooltip" aria-label="Text display options" title="Text display options">A</summary>
                        <div class="texts-properties-menu">
                          <div class="readerOptionsInline" aria-label="Reader controls">
                            <div class="optionLine">
                              <span class="optionLabel">Text</span>
                              <div class="show-source-translation-buttons" aria-label="Text mode">
                                <button type="button" data-mode="source">Source</button>
                                <button type="button" data-mode="translation">Translation</button>
                                <button type="button" data-mode="bilingual">Source with Translation</button>
                              </div>
                            </div>
                            <div class="optionLine">
                              <span class="optionLabel">Layout</span>
                              <div class="layout-options" aria-label="Layout">
                                <button type="button" data-layout="stacked">Stacked</button>
                                <button type="button" data-layout="side">Side</button>
                              </div>
                            </div>
                            <div class="optionLine">
                              <span class="optionLabel">Font Size</span>
                              <div>
                                <button type="button" class="font-size-button" data-font="-1" aria-label="Decrease font size">A-</button>
                                <button type="button" class="font-size-button" data-font="1" aria-label="Increase font size">A+</button>
                              </div>
                            </div>
                            <div class="optionLine">
                              <span class="optionLabel">Jump</span>
                              <select class="jump" id="jump" aria-label="Jump to section"></select>
                            </div>
                          </div>
                        </div>
                      </details>
                    </div>
                  </div>
                </header>
              </div>
              <div class="readerContent">
                <div class="textColumn">
                  <div id="reader" class="textRange basetext noCommentary mode-bilingual layout-stacked" tabindex="-1"></div>
                </div>
              </div>
            </div>
          </div>
        </main>
        <aside id="resourcePanel" class="resourcePanel" aria-hidden="true" aria-label="Resources">
          <div class="resourceHeader">
            <button type="button" class="resourceBack" id="resourceBack" aria-label="Back to text">‹</button>
            <div class="resourceTitle">Resources</div>
            <div class="resourceHeaderActions">
              <button type="button" class="resourceTool" aria-label="Resource tools">⌘</button>
              <button type="button" class="resourceClose" id="resourceClose" aria-label="Close resources">×</button>
            </div>
          </div>
          <div class="resourceBody">
            <h2>Acts</h2>
            <div id="actGrid" class="chapterGrid" aria-label="Acts"></div>
            <h2>Scenes</h2>
            <div id="sceneList" class="tocList" aria-label="Scenes"></div>
          </div>
        </aside>
      </div>
    </div>
  </div>

  <script id="tempest-data" type="application/json">{html.escape(data_json, quote=False)}</script>
  <script>
    const rows = JSON.parse(document.getElementById("tempest-data").textContent);
    const reader = document.getElementById("reader");
    const status = document.getElementById("status");
    const jump = document.getElementById("jump");
    const resourcePanel = document.getElementById("resourcePanel");
    const resourceBack = document.getElementById("resourceBack");
    const resourceClose = document.getElementById("resourceClose");
    const actGrid = document.getElementById("actGrid");
    const sceneList = document.getElementById("sceneList");
    const storeKey = "tempest-reader-settings-v2";
    const state = Object.assign({{ mode: "bilingual", layout: "stacked", font: 1 }}, readState());

    function readState() {{
      try {{
        return JSON.parse(localStorage.getItem(storeKey)) || {{}};
      }} catch {{
        return {{}};
      }}
    }}

    function saveState() {{
      localStorage.setItem(storeKey, JSON.stringify(state));
    }}

    function escapeText(value) {{
      return String(value).replace(/[&<>"']/g, char => ({{
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
      }}[char]));
    }}

    function formatLine(text) {{
      const safe = escapeText(text);
      return safe.replace(/^([A-Z][A-Z ]+):\\s*/, '<span class="speaker">$1:</span> ');
    }}

    function rowClass(row) {{
      const source = row.shakespearean_line;
      if (/^ACT /.test(source) || source === "EPILOGUE") return "heading-row act-row";
      if (/^SCENE /.test(source)) return "heading-row scene-row";
      if (/^(\\[_|Enter |Re-enter |Exit|Exeunt)/.test(source)) return "stage-row";
      return "";
    }}

    function displayRef(ref) {{
      const last = String(ref).split(".").pop();
      const number = Number(last);
      return Number.isFinite(number) ? String(number) : last;
    }}

    function romanActLabel(text) {{
      const roman = text.replace(/^ACT\\s+/, "").trim();
      return ({{ I: "1", II: "2", III: "3", IV: "4", V: "5" }}[roman]) || roman;
    }}

    function buildSections() {{
      const acts = [];
      const scenes = [];
      let currentAct = "";
      rows.forEach(row => {{
        const source = row.shakespearean_line;
        if (/^ACT /.test(source)) {{
          currentAct = romanActLabel(source);
          acts.push({{ label: currentAct, title: source, ref: row.ref }});
        }} else if (source === "EPILOGUE") {{
          acts.push({{ label: "E", title: "EPILOGUE", ref: row.ref }});
        }} else if (/^SCENE /.test(source)) {{
          const refParts = row.ref.split(".");
          scenes.push({{
            label: `${{refParts[0]}}.${{refParts[1]}}`,
            title: source.replace(/^SCENE\\s+/, "Scene "),
            ref: row.ref,
            act: refParts[0]
          }});
        }}
      }});
      return {{ acts, scenes }};
    }}

    const sections = buildSections();

    function render() {{
      const htmlRows = rows.map(row => `
        <section class="segment ${{rowClass(row)}}" data-ref="${{escapeText(row.ref)}}">
          <div class="ref" title="${{escapeText(row.ref)}}">${{escapeText(displayRef(row.ref))}}</div>
          <div class="contentSpan source en">${{formatLine(row.shakespearean_line)}}</div>
          <div class="contentSpan translation he">${{formatLine(row.modern_english_translation)}}</div>
        </section>
      `).join("");
      reader.innerHTML = htmlRows;
      buildJumpMenu();
      buildResourcePanel();
      applyState();
      restoreScroll();
    }}

    function buildJumpMenu() {{
      const options = rows
        .filter(row => /^(ACT |SCENE |EPILOGUE$)/.test(row.shakespearean_line))
        .map(row => `<option value="${{escapeText(row.ref)}}">${{escapeText(row.shakespearean_line.replace(/^SCENE /, "Scene "))}}</option>`);
      jump.innerHTML = `<option value="">Jump...</option>${{options.join("")}}`;
    }}

    function buildResourcePanel() {{
      actGrid.innerHTML = sections.acts.map(act => `
        <button type="button" class="chapterButton" data-resource-ref="${{escapeText(act.ref)}}" title="${{escapeText(act.title)}}">${{escapeText(act.label)}}</button>
      `).join("");
      sceneList.innerHTML = sections.scenes.map(scene => `
        <button type="button" class="tocButton" data-resource-ref="${{escapeText(scene.ref)}}" data-act="${{escapeText(scene.act)}}">${{escapeText(scene.label)}} · ${{escapeText(scene.title)}}</button>
      `).join("");
      updateResourceCurrent();
    }}

    function refParts(ref) {{
      const parts = String(ref || "").split(".");
      return {{ act: parts[0] || "", scene: parts[1] || "" }};
    }}

    function updateResourceCurrent(ref = state.lastRef) {{
      const current = refParts(ref);
      document.querySelectorAll("[data-resource-ref]").forEach(button => {{
        const buttonRef = refParts(button.dataset.resourceRef);
        const sameScene = button.classList.contains("tocButton") && buttonRef.act === current.act && buttonRef.scene === current.scene;
        const sameAct = button.classList.contains("chapterButton") && buttonRef.act === current.act;
        button.classList.toggle("current", sameScene || sameAct);
      }});
    }}

    function isMobile() {{
      return window.matchMedia("(max-width: 760px)").matches;
    }}

    function openResourcePanel(ref = state.lastRef) {{
      if (ref) {{
        state.lastRef = ref;
        saveState();
      }}
      updateResourceCurrent(ref);
      resourcePanel.classList.add("open");
      resourcePanel.setAttribute("aria-hidden", "false");
    }}

    function closeResourcePanel() {{
      resourcePanel.classList.remove("open");
      resourcePanel.setAttribute("aria-hidden", "true");
    }}

    function jumpToRef(ref, behavior = "smooth") {{
      const target = reader.querySelector(`[data-ref="${{CSS.escape(ref)}}"]`);
      if (!target) return;
      target.scrollIntoView({{ block: "start", behavior }});
      state.lastRef = ref;
      saveState();
      updateResourceCurrent(ref);
    }}

    function applyState() {{
      reader.className = `textRange basetext noCommentary mode-${{state.mode}} layout-${{state.layout}}`;
      document.documentElement.style.setProperty("--source-size", `${{Math.max(1.05, state.font * 1.48)}}rem`);
      document.documentElement.style.setProperty("--translation-size", `${{Math.max(1.0, state.font * 1.36)}}rem`);
      document.querySelectorAll("[data-mode]").forEach(button => button.classList.toggle("active", button.dataset.mode === state.mode));
      document.querySelectorAll("[data-layout]").forEach(button => button.classList.toggle("active", button.dataset.layout === state.layout));
      status.textContent = `${{state.mode === "bilingual" ? "Source with Translation" : state.mode === "source" ? "Source" : "Translation"}} · ${{state.layout === "side" ? "Side by side" : "Stacked"}}`;
      saveState();
    }}

    function restoreScroll() {{
      const savedRef = state.lastRef;
      if (!savedRef) return;
      requestAnimationFrame(() => {{
        const target = reader.querySelector(`[data-ref="${{CSS.escape(savedRef)}}"]`);
        if (target) target.scrollIntoView({{ block: "start" }});
      }});
    }}

    function rememberVisibleRef() {{
      const segments = [...reader.querySelectorAll(".segment")];
      const top = document.querySelector(".readerControlsOuter").offsetHeight + 8;
      const current = segments.find(segment => segment.getBoundingClientRect().bottom > top);
      if (current) {{
        state.lastRef = current.dataset.ref;
        saveState();
      }}
    }}

    document.querySelectorAll("[data-mode]").forEach(button => {{
      button.addEventListener("click", () => {{
        state.mode = button.dataset.mode;
        applyState();
      }});
    }});

    document.querySelectorAll("[data-layout]").forEach(button => {{
      button.addEventListener("click", () => {{
        state.layout = button.dataset.layout;
        applyState();
      }});
    }});

    document.querySelectorAll("[data-font]").forEach(button => {{
      button.addEventListener("click", () => {{
        state.font = Math.min(1.45, Math.max(0.82, state.font + Number(button.dataset.font) * 0.08));
        applyState();
      }});
    }});

    jump.addEventListener("change", () => {{
      if (!jump.value) return;
      jumpToRef(jump.value);
      jump.value = "";
    }});

    reader.addEventListener("click", event => {{
      const segment = event.target.closest(".segment");
      if (!segment) return;
      openResourcePanel(segment.dataset.ref);
    }});

    actGrid.addEventListener("click", event => {{
      const button = event.target.closest("[data-resource-ref]");
      if (!button) return;
      jumpToRef(button.dataset.resourceRef);
      if (isMobile()) closeResourcePanel();
    }});

    sceneList.addEventListener("click", event => {{
      const button = event.target.closest("[data-resource-ref]");
      if (!button) return;
      jumpToRef(button.dataset.resourceRef);
      if (isMobile()) closeResourcePanel();
    }});

    resourceBack.addEventListener("click", closeResourcePanel);
    resourceClose.addEventListener("click", closeResourcePanel);

    let scrollTimer = 0;
    document.addEventListener("scroll", () => {{
      clearTimeout(scrollTimer);
      scrollTimer = setTimeout(() => {{
        rememberVisibleRef();
        updateResourceCurrent();
      }}, 180);
    }}, {{ passive: true }});

    render();
  </script>
</body>
</html>
"""


def main():
    rows = load_rows()
    OUT_PATH.write_text(build_html(rows), encoding="utf-8")
    print(f"wrote {OUT_PATH}")
    print(f"embedded {len(rows)} rows")


if __name__ == "__main__":
    main()
