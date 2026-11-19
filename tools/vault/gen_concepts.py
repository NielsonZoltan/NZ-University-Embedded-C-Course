"""Concept notes from the hand-written lists in tools/vault/data/concepts/*.txt.

File format (one file per domain, numbered in learning order):

    @ 03 C Language | c                    <- folder name | tag   (first line)
    > One-paragraph intro for the domain's index note.
    # Pointers                             <- subgroup heading
    Pointer {pointers} | A variable holding an address. | Address-of Operator; Dereference
    ^ Name | ... (optional continuation of the previous card's idea text)

Each line: Name {alias1, alias2} | the idea (may contain [[links]]) | Related; Related
"""

from __future__ import annotations

import re
from pathlib import Path

from vaultlib import Note, Vault, concept_body, link, md_cell

CONCEPT_ROOT = "concepts"


def parse(path: Path):
    head = folder = tag = intro = None
    groups: list[tuple[str, list[tuple[str, list[str], str, list[str]]]]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("//"):
            continue
        if line.startswith("@"):
            folder, tag = [x.strip() for x in line[1:].split("|")]
            continue
        if line.startswith(">"):
            intro = (intro + " " if intro else "") + line[1:].strip()
            continue
        if line.startswith("#"):
            groups.append((line.lstrip("#").strip(), []))
            continue
        parts = [p.strip() for p in line.split("|")]
        name = parts[0]
        aliases: list[str] = []
        m = re.match(r"(.*?)\s*\{(.*)\}\s*$", name)
        if m:
            name, aliases = m.group(1).strip(), [x.strip() for x in m.group(2).split(",") if x.strip()]
        idea = parts[1] if len(parts) > 1 else ""
        related = [r.strip() for r in parts[2].split(";") if r.strip()] if len(parts) > 2 else []
        if not groups:
            groups.append(("General", []))
        groups[-1][1].append((name, aliases, idea, related))
    return folder, tag, intro or "", groups


def add_notes(v: Vault, data_dir: Path) -> int:
    n = 0
    domains = []
    # Reference notes already on disk win over a concept of the same name (e.g. HAL_Delay, inttypes.h),
    # even when this run didn't regenerate the reference part.
    ref_on_disk = {p.stem.lower() for p in (v.root / "reference").rglob("*.md")} if (v.root / "reference").exists() else set()
    for f in sorted(data_dir.glob("*.txt")):
        folder, tag, intro, groups = parse(f)
        title = re.sub(r"^\d+\s+", "", folder)
        index = f"{title} - Index"
        domains.append((folder, index))
        lines = []
        for gname, items in groups:
            lines.append(f"\n## {gname}")
            for name, aliases, idea, related in items:
                if not v.has(name) and name.lower() not in ref_on_disk:
                    v.add(Note(name, f"{CONCEPT_ROOT}/{folder}", ["concept", tag, "group-" + re.sub(r"[^a-z0-9]+", "-", gname.lower()).strip("-")],
                               concept_body(idea, related + [index]), aliases=aliases))
                    n += 1
                lines.append(f"- {link(name)}: {idea.split('. ')[0].rstrip('.')}")
        v.add(Note(index, f"{CONCEPT_ROOT}/{folder}", ["index", tag], (intro + "\n" + "\n".join(lines) +
                   "\n\n## Related\n- [[Firmware - Map]]\n"), status="index"))
    return n
