"""Shared helpers for the vault generator: a registry of notes, safe names, and safe writing.

Writing rule: a note is only (re)written if it doesn't exist yet, or if it still has exactly the
content the generator last wrote (checked with the `gen:` hash in its frontmatter). Any note you've
edited, even one character, is left alone.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path

# Characters Obsidian can't have in a file name or a [[link]].
_BAD = re.compile(r'[*"\\/<>:|?#^\[\]]')


def safe(name: str) -> str:
    """Make a note name safe for a file name and for [[links]]."""
    s = _BAD.sub(" ", name)
    s = re.sub(r"\s+", " ", s).strip().strip(".")
    return s


def link(name: str, label: str | None = None) -> str:
    n = safe(name)
    return f"[[{n}|{label}]]" if label and label != n else f"[[{n}]]"


def md_cell(s: str) -> str:
    """Make text safe inside a markdown table cell."""
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def one_line(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


@dataclass
class Note:
    name: str
    folder: str                    # relative to the vault root, '/' separated
    tags: list[str]
    body: str                      # markdown after the title
    status: str = "stub"
    aliases: list[str] = field(default_factory=list)
    extra_fm: dict[str, str] = field(default_factory=dict)

    @property
    def path(self) -> str:
        return f"{self.folder}/{self.name}.md"

    def render(self) -> str:
        fm = ["---", f"tags: [{', '.join(self.tags)}]", f"status: {self.status}"]
        if self.aliases:
            fm.append("aliases: [" + ", ".join(_yaml_str(a) for a in self.aliases) + "]")
        for k, v in self.extra_fm.items():
            fm.append(f"{k}: {v}")
        text = "\n".join(fm) + "\n---\n" + f"# {self.name}\n\n" + self.body.strip() + "\n"
        return _with_gen_hash(text)


def _yaml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


_GEN_RE = re.compile(r"^gen: [0-9a-f]{12}\n", re.M)


def _hash(text: str) -> str:
    return hashlib.sha1(_GEN_RE.sub("", text).encode("utf-8")).hexdigest()[:12]


def _with_gen_hash(text: str) -> str:
    h = _hash(text)
    return text.replace("\n---\n", f"\ngen: {h}\n---\n", 1)


def untouched(existing: str) -> bool:
    """True if a file still holds exactly what the generator wrote."""
    m = re.search(r"^gen: ([0-9a-f]{12})$", existing, re.M)
    return bool(m) and m.group(1) == _hash(existing)


class Vault:
    def __init__(self, root: Path):
        self.root = root
        self.notes: dict[str, Note] = {}       # lower-case name -> note
        self.aliases: dict[str, str] = {}      # lower-case alias -> note name

    # ---- registry ----
    def add(self, note: Note) -> Note:
        note.name = safe(note.name)
        key = note.name.lower()
        if key in self.notes:
            raise ValueError(f"duplicate note name: {note.name!r} ({self.notes[key].path} vs {note.path})")
        self.notes[key] = note
        for a in note.aliases:
            self.aliases.setdefault(safe(a).lower(), note.name)
        return note

    def has(self, name: str) -> bool:
        k = safe(name).lower()
        return k in self.notes or k in self.aliases

    def get(self, name: str) -> Note | None:
        return self.notes.get(safe(name).lower())

    # ---- links ----
    def unresolved_links(self) -> dict[str, list[str]]:
        """Link target -> notes that link to it, for targets with no note."""
        out: dict[str, list[str]] = {}
        for n in self.notes.values():
            for m in re.finditer(r"\[\[([^\]|#]+)", n.body):
                t = m.group(1).strip()
                if not self.has(t):
                    out.setdefault(t, []).append(n.name)
        return out

    # ---- writing ----
    def write(self, dry_run: bool = False) -> dict[str, int]:
        stats = {"created": 0, "updated": 0, "unchanged": 0, "kept (edited by you)": 0}
        for n in self.notes.values():
            p = self.root / n.path
            text = n.render()
            if p.exists():
                old = p.read_text(encoding="utf-8")
                if old == text:
                    stats["unchanged"] += 1
                    continue
                if not untouched(old):
                    stats["kept (edited by you)"] += 1
                    continue
                stats["updated"] += 1
            else:
                stats["created"] += 1
            if not dry_run:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
        return stats


STD_SECTIONS_TAIL = "## My notes\n\n\n## Sources\n"


def concept_body(idea: str, related: list[str], why: str = "", ours: str = "",
                 checks: list[str] | None = None, sources: list[str] | None = None) -> str:
    rel = "\n".join(f"- {link(r)}" for r in related) if related else ""
    chk = "\n".join(f"- {c}" for c in (checks or [])) or "- "
    src = "\n".join(f"- {s}" for s in (sources or [])) or "-"
    return (f"## The idea\n{idea}\n\n## Why it matters\n{why}\n\n## In our designs\n{ours}\n\n"
            f"## Related\n{rel}\n\n## Check yourself\n{chk}\n\n## My notes\n\n\n## Sources\n{src}\n")


def reference_body(summary: str, details: str, related: list[str], sources: list[str]) -> str:
    rel = "\n".join(f"- {link(r)}" for r in related) if related else ""
    src = "\n".join(f"- {s}" for s in sources) or "-"
    return (f"{summary.strip()}\n\n{details.strip()}\n\n## Related\n{rel}\n\n"
            f"## My notes\n\n\n## Sources\n{src}\n")
