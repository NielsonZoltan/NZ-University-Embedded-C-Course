"""Sync the flashcards straight into your Anki collection, keeping all review progress.

Usage (close Anki first):
    python tools/anki/sync_anki.py --dry-run     # show what would change, touch nothing
    python tools/anki/sync_anki.py               # do it (backs up your collection first)

What it does, matching cards by their permanent guid:
  - adds new cards
  - updates the text, tags and reverse setting of existing cards (review history is kept)
  - moves cards into the deck their .toml file says, if you moved them between files
  - renumbers the cards you haven't studied yet into learning order, so a new card added
    to an early deck is taught before cards from later decks
  - removes empty decks left behind by a reorganisation
  - lists notes that are in Anki but no longer in the source (--delete-removed deletes them)

Cards you have already studied keep their schedule. Only unstudied cards get renumbered.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_deck as bd  # noqa: E402

try:
    from anki.collection import Collection
    from anki.buildinfo import version as ANKI_LIB_VERSION
except ImportError:
    sys.exit("The anki package is not installed. Install the version that matches your Anki app\n"
             "(Help > About in Anki), e.g.:  pip install anki==26.9.4")

# Tags older versions of the deck used, safe to remove. The course used to be split into weeks.
LEGACY_TAGS = {"terms", "week1.5"} | {f"week{n}" for n in range(1, 9)}


def anki_base() -> Path:
    if sys.platform == "win32":
        return Path(os.environ["APPDATA"]) / "Anki2"
    if sys.platform == "darwin":
        return Path.home() / "Library/Application Support/Anki2"
    return Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share")) / "Anki2"


def find_collection(profile: str | None) -> Path:
    base = anki_base()
    profiles = sorted(p.parent.name for p in base.glob("*/collection.anki2"))
    if profile:
        path = base / profile / "collection.anki2"
        if not path.exists():
            sys.exit(f"No collection for profile {profile!r}. Profiles found: {profiles}")
        return path
    if len(profiles) != 1:
        sys.exit(f"Found profiles {profiles}. Pick one with --profile \"NAME\".")
    return base / profiles[0] / "collection.anki2"


def anki_running() -> bool:
    try:
        if sys.platform == "win32":
            out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq anki.exe", "/NH"],
                                 capture_output=True, text=True).stdout
            return "anki.exe" in out.lower()
        return subprocess.run(["pgrep", "-if", "anki"], capture_output=True).returncode == 0
    except OSError:
        return False


def ensure_notetype(col: Collection, mid: int) -> dict:
    """Find our note type (by id, then name), create it if missing, and keep its look current."""
    m = col.models.get(mid) or col.models.by_name(bd.MODEL_NAMES[mid])
    if m is None:
        m = col.models.new(bd.MODEL_NAMES[mid])
        for name in bd.FIELDS:
            col.models.add_field(m, col.models.new_field(name))
        for name, q, a in bd.TEMPLATES[mid]:
            t = col.models.new_template(name)
            t["qfmt"], t["afmt"] = q, a
            col.models.add_template(m, t)
        m["css"] = bd.CSS
        m["id"] = col.models.add_dict(m).id
        return col.models.get(m["id"])
    changed = m["css"] != bd.CSS
    m["css"] = bd.CSS
    for t, (_, q, a) in zip(m["tmpls"], bd.TEMPLATES[mid]):
        changed |= (t["qfmt"], t["afmt"]) != (q, a)
        t["qfmt"], t["afmt"] = q, a
    if changed:
        col.models.update_dict(m)
    return m


def sync(col: Collection, cards: list[bd.Card], root: str, delete_removed: bool) -> None:
    models = {mid: ensure_notetype(col, mid) for mid in bd.MODEL_NAMES}
    our_mids = {m["id"] for m in models.values()}
    managed_tags = {t for c in cards for t in c.tags} | {"p1", "p2", "p3"} | LEGACY_TAGS
    stats = dict(added=0, updated=0, moved=0, retyped=0)
    position_of_note: dict[int, int] = {}

    for c in cards:
        did = col.decks.id(c.deck, create=True)
        model = models[c.model_id]
        for p in c.media:
            col.media.add_file(p)
        nid = col.db.scalar("select id from notes where guid = ?", c.guid)
        if nid is None:
            note = col.new_note(model)
            note.guid = c.guid
            note.fields = list(c.fields)
            note.tags = list(c.tags)
            col.add_note(note, did)
            stats["added"] += 1
            position_of_note[note.id] = c.position
            continue

        note = col.get_note(nid)
        if note.mid != model["id"]:  # reverse setting changed: switch note type, keep history
            info = col.models.change_notetype_info(old_notetype_id=note.mid, new_notetype_id=model["id"])
            req = info.input
            req.note_ids.extend([nid])
            col.models.change_notetype_of_notes(req)
            note = col.get_note(nid)
            stats["retyped"] += 1
        keep = [t for t in note.tags if t not in managed_tags]  # e.g. leech, marked
        new_tags = list(dict.fromkeys(c.tags + keep))
        if list(note.fields) != c.fields or sorted(note.tags) != sorted(new_tags):
            note.fields = list(c.fields)
            note.tags = new_tags
            col.update_note(note)
            stats["updated"] += 1
        wrong_deck = [cid for cid in note.card_ids() if col.get_card(cid).did != did]
        if wrong_deck:
            col.set_deck(wrong_deck, did)
            stats["moved"] += len(wrong_deck)
        position_of_note[nid] = c.position

    # Renumber every unstudied card into learning order (studied cards are untouched).
    nids = list(position_of_note)
    new_cards = col.db.all(
        f"select id, nid, ord from cards where type = 0 and nid in ({','.join(map(str, nids))})")
    new_cards.sort(key=lambda r: (position_of_note[r[1]], r[2]))
    if new_cards:
        col.sched.reposition_new_cards(card_ids=[r[0] for r in new_cards], starting_from=1,
                                       step_size=1, randomize=False, shift_existing=False)

    # Notes of our types that are no longer in the source.
    source = {c.guid for c in cards}
    orphans = [(nid, g, f) for nid, g, f in col.db.all(
        f"select id, guid, flds from notes where mid in ({','.join(map(str, our_mids))})")
        if g not in source]
    if orphans:
        print(f"\n{len(orphans)} note(s) in Anki are no longer in the source:")
        for _, _, flds in orphans[:10]:
            print("   -", flds.split("\x1f")[0][:80])
        if delete_removed:
            col.remove_notes([nid for nid, _, _ in orphans])
            print("   deleted.")
        else:
            print("   kept. Run with --delete-removed to delete them (this loses their history).")

    # Remove decks under the root that are now empty and not used by the source.
    used = {c.deck for c in cards}
    used |= {"::".join(d.split("::")[:i]) for d in used for i in range(1, d.count("::") + 1)}
    empty = [d for d in col.decks.all_names_and_ids()
             if d.name.startswith(root + "::") and d.name not in used
             and col.decks.card_count(d.id, include_subdecks=True) == 0]
    if empty:
        col.decks.remove([d.id for d in empty])
        print(f"\nRemoved empty decks: {', '.join(d.name for d in empty)}")

    studied = col.db.scalar(
        f"select count(*) from cards where type != 0 and nid in ({','.join(map(str, nids))})")
    print(f"\nAdded {stats['added']} notes, updated {stats['updated']}, moved {stats['moved']} cards "
          f"to new decks, switched {stats['retyped']} between one-way/reversed.")
    print(f"Put {len(new_cards)} unstudied cards in learning order. {studied} studied cards keep their schedule.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", nargs="?", type=Path, default=bd.DEFAULT_SRC)
    ap.add_argument("-n", "--name", default=bd.DEFAULT_ROOT, help="root deck name")
    ap.add_argument("--profile", help="Anki profile name (needed if you have more than one)")
    ap.add_argument("--collection", type=Path, help="path to a collection.anki2 (overrides --profile)")
    ap.add_argument("--dry-run", action="store_true", help="run against a temporary copy and report")
    ap.add_argument("--delete-removed", action="store_true",
                    help="delete notes that are no longer in the source")
    a = ap.parse_args()

    path = a.collection or find_collection(a.profile)
    if anki_running():
        sys.exit("Anki is running. Close it first (the sync edits its collection directly).")
    print(f"anki library {ANKI_LIB_VERSION}; collection {path}")
    cards = bd.load_cards(a.src.resolve(), a.name)

    if a.dry_run:
        tmp = Path(tempfile.mkdtemp())
        for f in path.parent.glob(path.name + "*"):  # collection plus any -wal file
            shutil.copy2(f, tmp / f.name)
        target = tmp / path.name
        print("DRY RUN on a temporary copy. Your collection is not touched.")
    else:
        backups = bd.HERE / "out" / "backups"
        backups.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        for f in path.parent.glob(path.name + "*"):
            shutil.copy2(f, backups / f"{stamp}-{f.name}")
        print(f"Backed up the collection to {backups}")
        target = path

    col = Collection(str(target))
    try:
        sync(col, cards, a.name, a.delete_removed)
    finally:
        col.close()
    if a.dry_run:
        shutil.rmtree(tmp, ignore_errors=True)
    else:
        print("\nDone. Open Anki. If you use AnkiWeb, it may ask for a one-way sync once.")


if __name__ == "__main__":
    main()
