# tools/

Helper scripts for the course. Each tool gets its own folder with a README. Tools any course could use live in the shared submodule `nzu/`; only course-specific ones live here.

| Tool | What it does |
|------|--------------|
| [nzu/](nzu/) | Git submodule: the shared [NZ University tools](https://github.com/NielsonZoltan/NZ-University-Tools). `nzu/anki/` syncs [`flashcards/`](../flashcards/) into Anki under the **NZ Embedded C** deck (set in [`course.toml`](../course.toml)). Run `git submodule update --init` after cloning |
| [vault/](vault/) | Generates the Obsidian vault: concept notes plus reference notes for every register, driver function, compiler option and gdb command |
