#!/usr/bin/env python3
"""Render one synthetic handoff, check its facts and count local tokenizers."""
import csv
import importlib.metadata
import io
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
FACTS = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
TOKENIZER_ROOT = Path(os.environ.get("TOKENIZER_ROOT", "/opt/tok"))
TOKENIZERS = {
    "GPT-4o (Xenova/gpt-4o, o200k)": TOKENIZER_ROOT / "gpt-4o/tokenizer.json",
    "Qwen2.5 (Qwen/Qwen2.5-7B, optional)": TOKENIZER_ROOT / "qwen2.5/tokenizer.json",
}


def render():
    en = [f["en"] for f in FACTS]
    pt = [f["pt"] for f in FACTS]
    # Quoted JSON strings are also valid YAML scalar strings.
    structured = {f["id"]: f["en"] for f in FACTS}
    csv_buffer = io.StringIO(newline="")
    writer = csv.writer(csv_buffer, lineterminator="\n")
    writer.writerow(["fact", "statement"])
    writer.writerows(structured.items())
    prose = " ".join(en)
    # Deliberately simple global replacements; no model or external service.
    abbreviated = prose.replace("The ", "").replace("the ", "").replace(" is ", ": ")
    return {
        "Portuguese prose": " ".join(pt),
        "English prose": prose,
        "Bullets": "\n".join("- " + s for s in en),
        "JSON": json.dumps(structured, ensure_ascii=False, indent=2),
        "YAML": "\n".join(f'{k}: {json.dumps(v, ensure_ascii=False)}' for k, v in structured.items()),
        "CSV": csv_buffer.getvalue(),
        "Abbreviated English": abbreviated,
    }


def check(name, text):
    # Whole statements are conservative: a paraphrase may be reported missing.
    # Normalizing the known rule allows its intentional wording changes, while
    # still checking every character of each original statement's content.
    if name == "Abbreviated English":
        text = " ".join(text.split())
        expected = [f["en"].replace("The ", "").replace("the ", "").replace(" is ", ": ") for f in FACTS]
    else:
        expected = [f["pt" if name == "Portuguese prose" else "en"] for f in FACTS]
    return [f["id"] for f, statement in zip(FACTS, expected) if statement not in text]


def main():
    forms = render()
    for name, text in forms.items():
        missing = check(name, text)
        print(f"{name}: missing facts: {', '.join(missing) if missing else 'none'}")
        if missing:
            raise SystemExit("Fact check failed")
    try:
        from tokenizers import Tokenizer
        version = importlib.metadata.version("tokenizers")
    except ImportError as exc:
        raise SystemExit("Install the tokenizers library locally; no download is performed by this script.") from exc
    if not TOKENIZERS["GPT-4o (Xenova/gpt-4o, o200k)"].is_file():
        raise SystemExit("Missing required local GPT-4o tokenizer: " + str(TOKENIZERS["GPT-4o (Xenova/gpt-4o, o200k)"]))
    print(f"\ntokenizers {version}; add_special_tokens=False")
    for label, path in TOKENIZERS.items():
        if not path.is_file():
            print(f"\n{label}: unavailable ({path})")
            continue
        tokenizer = Tokenizer.from_file(str(path))
        counts = {name: len(tokenizer.encode(text, add_special_tokens=False).ids) for name, text in forms.items()}
        baseline = counts["English prose"]
        print(f"\n{label}\n| Form | Tokens | Change vs English prose |\n|---|---:|---:|")
        for name, count in counts.items():
            print(f"| {name} | {count} | {(count / baseline - 1) * 100:+.1f}% |")


if __name__ == "__main__":
    main()
