#!/usr/bin/env python3
"""Parse the apothecary content documents into app-data.json.

Replicates the original parser's schema and quirks so regenerated data
matches the app's expectations:
- remedies: id, title, category (Shelf), topic, support, ingredients,
  steps (list), use, storage, safety. Lines that don't match a known
  field are ignored (e.g. the Sebi-framework note, For women/men lines,
  and the "Ingredients (per day):" line on #13, whose ingredients stays '').
- protocols: id, title, category (System), topic, support, body (full
  section text after the heading line, trailing --- separators stripped).
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
REMEDIES_MD = BASE / "files" / "Original-Remedies-48-Picked.md"
PROTOCOLS_MD = BASE / "files" / "Original-Protocols-39-Picked.md"
OUT = BASE / "hidden_files" / "app-data.json"

HEADING = re.compile(r"^### (\d+)\. (.+?)\s*$")


def split_sections(text):
    sections = []
    current = None
    for line in text.splitlines():
        m = HEADING.match(line)
        if m:
            if current:
                sections.append(current)
            current = {"id": int(m.group(1)), "title": m.group(2), "lines": []}
        elif current is not None:
            current["lines"].append(line)
    if current:
        sections.append(current)
    return sections


def parse_remedy(sec):
    out = {"id": sec["id"], "title": sec["title"], "category": "",
           "topic": "", "support": "", "ingredients": "", "steps": [],
           "use": "", "storage": "", "safety": ""}
    for line in sec["lines"]:
        s = line.strip()
        if s.startswith("**Shelf:**"):
            parts = s.split(" | ")
            out["category"] = parts[0].replace("**Shelf:**", "").strip()
            if len(parts) > 1:
                out["topic"] = parts[1].replace("**Topic:**", "").strip()
        elif s.startswith("**Traditionally used to support:**"):
            out["support"] = s.replace("**Traditionally used to support:**", "").strip()
        elif s.startswith("**Ingredients:**"):
            out["ingredients"] = s.replace("**Ingredients:**", "").strip()
        elif re.match(r"^\d+\. ", s):
            out["steps"].append(re.sub(r"^\d+\. ", "", s).strip())
        elif s.startswith("**How to use + serving:**"):
            out["use"] = s.replace("**How to use + serving:**", "").strip()
        elif s.startswith("**Storage:**"):
            out["storage"] = s.replace("**Storage:**", "").strip()
        elif s.startswith("**Safety:**"):
            out["safety"] = s.replace("**Safety:**", "", 1).strip()
    return out


def parse_protocol(sec):
    out = {"id": sec["id"], "title": sec["title"], "category": "",
           "topic": "", "support": "", "body": ""}
    body_lines = []
    for line in sec["lines"]:
        s = line.strip()
        if s.startswith("## "):
            break  # section header (e.g. "## World Traditions") is document structure, not protocol content
        if s.startswith("**System:**"):
            parts = s.split(" | ")
            out["category"] = parts[0].replace("**System:**", "").strip()
            if len(parts) > 1:
                out["topic"] = parts[1].replace("**Topic:**", "").strip()
        elif s.startswith("**Traditionally used to support:**"):
            out["support"] = s.replace("**Traditionally used to support:**", "").strip()
        body_lines.append(line)
    while body_lines and body_lines[-1].strip() in ("", "---"):
        body_lines.pop()
    while body_lines and body_lines[0].strip() == "":
        body_lines.pop(0)
    out["body"] = "\n".join(body_lines).strip()
    return out


def main():
    remedies = [parse_remedy(s) for s in split_sections(REMEDIES_MD.read_text())]
    protocols = [parse_protocol(s) for s in split_sections(PROTOCOLS_MD.read_text())]
    assert len(remedies) == 150, f"remedies: {len(remedies)}"
    assert len(protocols) == 150, f"protocols: {len(protocols)}"
    assert [r["id"] for r in remedies] == list(range(1, 151))
    assert [p["id"] for p in protocols] == list(range(1, 151))
    for r in remedies:
        for field in ("title", "category", "topic", "support", "use", "storage", "safety"):
            assert r[field], f"remedy {r['id']} missing {field}"
        assert r["steps"], f"remedy {r['id']} has no steps"
    for p in protocols:
        for field in ("title", "category", "topic", "support", "body"):
            assert p[field], f"protocol {p['id']} missing {field}"
    data = {"remedies": remedies, "protocols": protocols}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print(f"wrote {OUT}: {len(remedies)} remedies, {len(protocols)} protocols")


if __name__ == "__main__":
    main()
