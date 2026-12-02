---
tags: [concept, build, group-stages]
status: seed
---
# Compilation Stages

## The idea
Preprocess (.i), compile (.s), assemble (.o), link (.elf).

`gcc main.c led.c -o blink` hides four separate steps. You can stop after each one:

| Stage | Tool | In → out | See it with |
|---|---|---|---|
| Preprocess | `cpp` | `.c` → `.i` | `gcc -E main.c -o main.i` |
| Compile | `cc1` | `.i` → `.s` (assembly) | `gcc -S main.c` |
| Assemble | `as` | `.s` → `.o` (object file) | `gcc -c main.c` |
| Link | `ld` | all `.o` + libraries → executable | `gcc main.o led.o -o blink` |

- The **preprocessor** handles `#include`, `#define` and `#if`; its output is plain C.
- The **compiler** turns one `.c` file (one *translation unit*) into assembly. It only sees that
  one file plus what was `#include`d, which is why it needs declarations from headers.
- The **assembler** turns assembly into machine code, leaving holes for addresses it doesn't
  know yet (calls to functions in other files).
- The **[[Linker]]** joins all object files, fills in the holes, and places everything at final
  addresses.

## Why it matters
Knowing the stage tells you where to look when a build fails:
- "No such file" for a header: preprocessor (include path, `-I`).
- "'x' undeclared", type errors: compiler (missing declaration or `#include`).
- "undefined reference to `foo`" or "multiple definition of `foo`": linker (a `.c` file or
  library wasn't linked, or a definition is in a header).

## In our designs
- Module 2 exercise 1 makes you trigger both compiler and linker errors on purpose and say which
  is which.
- For the STM32 the tools are `arm-none-eabi-gcc` and friends, which CubeIDE runs for you; the
  Console view shows each command. The output is an [[ELF File]] (`.elf`) plus, optionally,
  `.hex`/`.bin`.

## Related
- [[Preprocessor]]
- [[Object File]]
- [[Linker]]
- [[Build Toolchain - Index]]

## Check yourself
- Which stage produces "undefined reference to `led_init`", and what usually fixes it?
- What command shows you the code after macros are expanded?
- Why does the compiler need a function's prototype but not its body?

## My notes


## Sources
- Translation phases: ISO/IEC 9899:2011 (C11) 5.1.1.2.
- `-E`, `-S`, `-c`: GCC manual, "Options Controlling the Kind of Output".
- Module 2 exercise 1: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
