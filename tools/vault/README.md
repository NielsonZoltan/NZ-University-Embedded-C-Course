# Vault generator

Builds the course's Obsidian vault: about 1,500 concept notes plus about 10,500 reference notes generated from real
sources. Start reading at [`Firmware - Map.md`](../../Firmware%20-%20Map.md).

```sh
python tools/vault/generate.py --fetch     # first time: download ST's public CMSIS/HAL repos into tools/vault/.sources
python tools/vault/generate.py             # generate or refresh notes
python tools/vault/generate.py --dry-run --show-unresolved   # report, including links to notes that don't exist
python tools/vault/generate.py --only concepts               # just one part
```

## Your edits are safe

Every generated note carries a `gen:` hash in its frontmatter. On a re-run, a note is only rewritten if its content
still matches that hash exactly. Edit anything (fill in "My notes", change `status`, fix a typo) and the generator
leaves that note alone from then on.

## Where the notes come from

| Folder | Source | Notes |
|---|---|---|
| `concepts/` | Hand-written lists in `data/concepts/*.txt` | Base concepts, one per idea, numbered by learning order |
| `reference/STM32L412 Registers/` | `STM32L412.svd` from STM32CubeIDE; macros checked against ST's `stm32l412xx.h` | Every peripheral, register and bit field |
| `reference/Interrupts (STM32L412)/` | `IRQn_Type` in `stm32l412xx.h` | Every interrupt |
| `reference/Cortex-M4 Core Registers/` | CMSIS `core_cm4.h` | NVIC, SCB, SysTick, MPU, FPU, DWT, ITM registers |
| `reference/HAL Drivers/`, `reference/LL Drivers/` | Doxygen comments in ST's `stm32l4xx-hal-driver` (BSD-3) | Every HAL/LL function for peripherals the L412 has; LL notes link to the registers they touch (`@rmtoll`) |
| `reference/CMSIS-Core Functions/` | CMSIS-Core headers (Apache-2.0) | NVIC/SysTick functions and intrinsics |
| `reference/GCC Options/` | `arm-none-eabi-gcc --help=...` | C warnings, optimisation, ARM target, C language and general options |
| `reference/Linker Options/` | `arm-none-eabi-ld --help` | |
| `reference/GDB Commands/` | `arm-none-eabi-gdb -batch -ex "help all"` | Internal and other-language commands left out |
| `reference/C Library/` | newlib headers in the toolchain, plus `data/libc_descriptions.txt` | Every function, tagged `c-standard` or `newlib-extension` |

The SVD file and the toolchain are found automatically in `C:/ST/STM32CubeIDE_*`. Override them with `--svd` and
`--toolchain`.

## Adding concepts

Add lines to a file in `data/concepts/` (format at the top of [`gen_concepts.py`](gen_concepts.py)):

```
Name {alias, other alias} | One-sentence idea | Related Note; Another Note
```

Then run the generator with `--dry-run --show-unresolved` to catch links to notes that don't exist, and run it for
real. To start a concept from scratch in Obsidian instead, use `_templates/Concept.md`.
