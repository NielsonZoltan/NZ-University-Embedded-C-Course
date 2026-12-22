# NZ University Embedded C

This course covers C and STM32 firmware for the NUCLEO-L412KB. Start with [README.md](README.md), [Firmware - Map.md](<Firmware - Map.md>), and [CLAUDE.md](CLAUDE.md). Use [ROADMAP.md](ROADMAP.md) to see the proposed curriculum work.

## Editing workflow

- Keep numbered modules, vault notes, and flashcard prerequisites aligned. Edit generated concepts through `tools/vault/data/concepts/` and generated register material through `tools/vault/`. Follow the concept template and leave human review status to the reviewer.
- State which C standard or STM32 part a hardware-specific claim depends on. Check register and pin behavior against the manufacturer documentation. Report any build or board test actually performed.
- In `flashcards/`, preserve existing GUIDs when rewording or moving cards. Use p1 for facts that help catch common mistakes, p2 for transferable reasoning, and p3 for lookup material. Include the assumptions needed to answer a card.
- Run `python tools/nzu/vault_check.py`. For flashcards run `python tools/nzu/anki/sync_anki.py --dry-run --suspend-reference` with Anki closed before any requested live sync. The shared scripts belong in `NZ-University-Tools`.

For teaching sessions, see [.claude/skills/nzu-teacher/SKILL.md](.claude/skills/nzu-teacher/SKILL.md). Keep the learner's progress in `~/NZ-University/Progress.md` and personal notes out of course commits.
