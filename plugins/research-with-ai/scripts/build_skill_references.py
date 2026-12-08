#!/usr/bin/env python3
"""Copy sections of method/*.md into each skill's references/ folder.

The method documents in method/ are the single source. Each skill gets only the
sections listed for it in method/skill-map.json, so every skill folder is
self-contained (no paths into other skills). Run after editing method/*.md:

    python3 scripts/build_skill_references.py          # write
    python3 scripts/build_skill_references.py --check  # exit 1 if out of date
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
METHOD = ROOT / "method"
SKILLS = ROOT / "skills"
HEADER = "<!-- Generated from method/ by scripts/build_skill_references.py. Edit method/*.md instead. -->\n"
HEAD = re.compile(r"^(#{2,3}) (\d+(?:\.\d+)?)\.? ")


def load_docs():
    docs = {}
    for p in sorted(METHOD.glob("[0-9][0-9]-*.md")):
        docs[p.name[:2]] = (p.name, p.read_text(encoding="utf-8").splitlines())
    return docs


def doc_title(lines):
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def extract(lines, section):
    """Lines of the heading `section` up to the next heading of same or higher level."""
    level = 2 if "." not in section else 3
    start = None
    for i, line in enumerate(lines):
        m = HEAD.match(line)
        if not m:
            continue
        lv, num = len(m.group(1)), m.group(2)
        if start is None:
            if lv == level and num == section:
                start = i
        elif lv <= level:
            return lines[start:i]
    if start is None:
        raise KeyError(section)
    return lines[start:]


def build():
    docs = load_docs()
    spec = json.loads((METHOD / "skill-map.json").read_text(encoding="utf-8"))
    out = {}
    for skill, files in spec.items():
        if skill.startswith("_"):
            continue
        for fname, refs in files.items():
            parts = [HEADER]
            last_doc = None
            for ref in refs:
                d, sec = ref.split(":")
                name, lines = docs[d]
                if d != last_doc:
                    parts.append(f"\n# From {d} — {doc_title(lines)}\n")
                    last_doc = d
                try:
                    body = extract(lines, sec)
                except KeyError:
                    sys.exit(f"{skill}/{fname}: section {ref} not found in {name}")
                parts.append("\n" + "\n".join(body).rstrip() + "\n")
            out[SKILLS / skill / "references" / fname] = "".join(parts)
    return spec, out


def main():
    check = "--check" in sys.argv
    spec, out = build()
    stale = []
    for path, text in out.items():
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != text:
            stale.append(path)
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
    # generated files no longer in the map
    for skill in spec:
        ref = SKILLS / skill / "references"
        if not ref.is_dir():
            continue
        for p in ref.glob("*.md"):
            if p not in out and p.read_text(encoding="utf-8").startswith(HEADER):
                stale.append(p)
                if not check:
                    p.unlink()
    for p in stale:
        print(("stale: " if check else "wrote: ") + str(p.relative_to(ROOT)))
    if check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
