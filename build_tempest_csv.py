#!/usr/bin/env python3
import csv
import json
import re
import sys
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "tempest-gutenberg-1540.txt"
ROWS_JSON = ROOT / "tempest_rows.json"
OUT_CSV = ROOT / "tempest_modern_english.csv"

SPEAKER_RE = re.compile(r"^[A-Z][A-Z ]{1,30}\.$")
ACT_RE = re.compile(r"^ACT [IVX]+$")
SCENE_RE = re.compile(r"^SCENE [IVX]+\. .+")


def clean(s: str) -> str:
    s = s.replace("\r", "")
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def normalize_translation(original: str, modern: str) -> str:
    modern = clean(modern)
    modern = re.sub(r"^SPEAKER:\s*", "", modern)
    speaker_match = re.match(r"^([A-Z][A-Z ]+):\s*(.*)$", original)
    if not speaker_match:
        return modern

    speaker = speaker_match.group(1)
    modern = re.sub(r"^[A-Z][A-Z ]+:\s*", "", modern)
    modern = re.sub(rf"^{re.escape(speaker.title())}:\s*", "", modern)
    modern = re.sub(rf"^{re.escape(speaker.capitalize())}:\s*", "", modern)
    return f"{speaker}: {modern}"


def is_stage(line: str) -> bool:
    stripped = line.strip()
    return (
        stripped.startswith("[_")
        or stripped.startswith("Enter ")
        or stripped.startswith("Re-enter ")
        or stripped.startswith("Exit ")
        or stripped.startswith("Exeunt")
    )


def make_ref(act, scene, row_num):
    if act is None:
        return f"front.{row_num:03d}"
    if scene == "E":
        return f"{act}.E.{row_num:03d}"
    if scene is None:
        return f"{act}.0.{row_num:03d}"
    return f"{act}.{scene}.{row_num:03d}"


def add_row(rows, act, scene, scene_row_num, original):
    rows.append(
        {
            "ref": make_ref(act, scene, scene_row_num),
            "original": original,
        }
    )


def flush_speech(rows, speaker, buffer, act, scene, scene_row_num):
    if not speaker or not buffer:
        buffer.clear()
        return scene_row_num

    text = clean(" ".join(buffer))
    words = text.split()
    pending_words = []

    for word in words:
        pending_words.append(word)
        pending = " ".join(pending_words)
        can_break = (
            len(pending) >= 80
            and re.search(r"[.!?:;]$|--$|-$", word)
        )
        comma_break = len(pending) >= 130 and word.endswith(",")
        hard_break = len(pending) >= 175
        if can_break or comma_break or hard_break:
            scene_row_num += 1
            add_row(rows, act, scene, scene_row_num, f"{speaker}: {pending}")
            pending_words = []

    if pending_words:
        pending = " ".join(pending_words)
        scene_row_num += 1
        add_row(rows, act, scene, scene_row_num, f"{speaker}: {pending}")
    buffer.clear()
    return scene_row_num


def parse_source():
    text = SOURCE.read_text(encoding="utf-8")
    start = text.index("\nACT I\n\nSCENE I.") + 1
    end = text.index("*** END OF THE PROJECT GUTENBERG EBOOK THE TEMPEST ***")
    lines = text[start:end].splitlines()

    rows = []
    speaker = None
    speech_buffer = []
    in_epilogue = False
    act = None
    scene = None
    scene_row_num = 0
    pending_heading = ""

    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if line in {"THE END"}:
            break

        if ACT_RE.match(line) or SCENE_RE.match(line) or line == "EPILOGUE":
            if pending_heading:
                scene_row_num += 1
                add_row(rows, act, scene, scene_row_num, clean(pending_heading))
                pending_heading = ""
            scene_row_num = flush_speech(rows, speaker, speech_buffer, act, scene, scene_row_num)
            speaker = None
            if ACT_RE.match(line):
                act = {"ACT I": 1, "ACT II": 2, "ACT III": 3, "ACT IV": 4, "ACT V": 5}[line]
                scene = None
                scene_row_num = 1
                add_row(rows, act, scene, scene_row_num, clean(line))
            elif SCENE_RE.match(line):
                scene = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}[line.split()[1].rstrip(".")]
                scene_row_num = 0
                pending_heading = line
            else:
                scene = "E"
                scene_row_num = 1
                add_row(rows, act, scene, scene_row_num, clean(line))
            in_epilogue = line == "EPILOGUE"
            continue

        if pending_heading:
            if is_stage(line) or SPEAKER_RE.match(line) or ACT_RE.match(line):
                scene_row_num += 1
                add_row(rows, act, scene, scene_row_num, clean(pending_heading))
                pending_heading = ""
            else:
                pending_heading = f"{pending_heading} {line}"
                continue

        if SPEAKER_RE.match(line):
            scene_row_num = flush_speech(rows, speaker, speech_buffer, act, scene, scene_row_num)
            speaker = line[:-1]
            continue

        if is_stage(line):
            scene_row_num = flush_speech(rows, speaker, speech_buffer, act, scene, scene_row_num)
            scene_row_num += 1
            add_row(rows, act, scene, scene_row_num, clean(line))
            continue

        if in_epilogue and speaker is None:
            speaker = "PROSPERO"

        if speaker:
            speech_buffer.append(line)
        else:
            scene_row_num += 1
            add_row(rows, act, scene, scene_row_num, clean(line))

    if pending_heading:
        scene_row_num += 1
        add_row(rows, act, scene, scene_row_num, clean(pending_heading))
    flush_speech(rows, speaker, speech_buffer, act, scene, scene_row_num)
    return rows


def load_existing_translations():
    if ROWS_JSON.exists():
        return json.loads(ROWS_JSON.read_text(encoding="utf-8"))
    return []


def save_rows(pairs):
    ROWS_JSON.write_text(json.dumps(pairs, ensure_ascii=False, indent=2), encoding="utf-8")
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ref", "shakespearean_line", "modern_english_translation"])
        writer.writerows((p["ref"], p["original"], p["modern"]) for p in pairs)


def translate_batch(model, originals):
    if len(originals) == 1:
        return [translate_one(model, originals[0])]

    numbered = "\n".join(f"{i+1}. {row['original']}" for i, row in enumerate(originals))
    prompt = f"""
Translate each Shakespeare line into clear modern English for a student reader.

Rules:
- Return only valid JSON with this shape: {{"translations": ["...", "..."]}}
- The translations array must contain exactly {len(originals)} strings, in the same order.
- Keep names, act labels, and scene labels recognizable.
- If a line begins with a speaker name and colon, use that same speaker prefix exactly once.
- For stage directions, use plain modern stage-direction wording.
- Do not add explanations, commentary, footnotes, or markdown.
- Keep each translation about as concise as the original.

Lines:
{numbered}
""".strip()
    payload = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {"temperature": 0.1},
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        envelope = json.loads(response.read().decode("utf-8"))
    out = envelope["response"].strip()
    data = json.loads(out)
    translations = data.get("translations") if isinstance(data, dict) else data
    if not isinstance(translations, list) or len(translations) != len(originals):
        raise ValueError(f"Expected {len(originals)} translations, got {len(translations) if isinstance(translations, list) else type(translations)}")
    return [
        normalize_translation(original["original"], str(item))
        for original, item in zip(originals, translations)
    ]


def translate_one(model, row):
    prompt = f"""
Translate this Shakespeare line into clear modern English for a student reader.

Rules:
- Return only the translated line as plain text.
- If the line begins with a speaker name and colon, use that same speaker prefix exactly once.
- For stage directions, use plain modern stage-direction wording.
- Do not add explanations, commentary, footnotes, or markdown.
- Keep the translation concise.

Line:
{row["original"]}
""".strip()
    payload = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.1},
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        envelope = json.loads(response.read().decode("utf-8"))
    translation = envelope["response"].strip()
    translation = re.sub(r"^Translation:\s*", "", translation, flags=re.IGNORECASE)
    translation = translation.strip('"')
    return normalize_translation(row["original"], translation)


def main():
    model = sys.argv[1] if len(sys.argv) > 1 else "llama3.1:latest"
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    restart = "--restart" in sys.argv
    if restart:
        ROWS_JSON.unlink(missing_ok=True)
        OUT_CSV.unlink(missing_ok=True)
    originals = parse_source()
    pairs = load_existing_translations()
    changed = False
    for pair in pairs:
        normalized = normalize_translation(pair["original"], pair["modern"])
        if normalized != pair["modern"]:
            pair["modern"] = normalized
            changed = True
    if changed:
        save_rows(pairs)
    done = len(pairs)

    if done > len(originals):
        raise SystemExit("Existing translation file has more rows than parsed source.")

    for original, pair in zip(originals, pairs):
        if pair.get("original") != original["original"] or pair.get("ref") != original["ref"]:
            raise SystemExit(
                "Existing translations do not match parsed source. "
                "Move tempest_rows.json aside and rerun."
            )

    while done < len(originals):
        current_batch_size = min(batch_size, len(originals) - done)
        while True:
            batch = originals[done : done + current_batch_size]
            try:
                translations = translate_batch(model, batch)
                break
            except Exception:
                if current_batch_size == 1:
                    raise
                current_batch_size = max(1, current_batch_size // 2)
        for original, modern in zip(batch, translations):
            pairs.append({"ref": original["ref"], "original": original["original"], "modern": modern})
        done = len(pairs)
        save_rows(pairs)
        print(f"saved {done}/{len(originals)} rows", flush=True)

    save_rows(pairs)
    print(f"wrote {OUT_CSV}")


if __name__ == "__main__":
    main()
