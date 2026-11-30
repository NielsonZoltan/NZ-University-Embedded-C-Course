---
tags: [concept, build, group-build-systems]
status: seed
---
# Make

## The idea
Builds targets from rules in a Makefile, rebuilding only what changed.

A rule says: to make this **target**, you need these **prerequisites**, and here's the
**recipe** (commands, each line indented with a **tab**). Make compares file timestamps and only
reruns recipes whose target is older than a prerequisite.

```make
CC     = gcc
CFLAGS = -Wall -Wextra -O2

blink: main.o led.o            # link step
	$(CC) $^ -o $@

%.o: %.c led.h                 # pattern rule: any .o from its .c
	$(CC) $(CFLAGS) -c $< -o $@

clean:
	rm -f *.o blink
.PHONY: clean
```

`$@` is the target, `$<` the first prerequisite, `$^` all of them. Run `make` (first target),
`make clean`, or `make -j8` to build in parallel.

## Why it matters
On a project with dozens of `.c` files, rebuilding everything on each change is slow, and typing
gcc commands by hand is error-prone. Make (or a generator like CMake that writes Makefiles or
Ninja files for you) is the standard answer, and it's what lets a CI server build your firmware
without an IDE.

Classic pitfalls: spaces instead of a tab ("missing separator"), and forgetting header
dependencies, so a changed `.h` doesn't trigger a rebuild (GCC's `-MMD -MP` generates those
dependency files automatically).

## In our designs
- STM32CubeIDE generates Makefiles in `Debug/` and `Release/` (`makefile`, `subdir.mk`) and runs
  `make` when you press Build. You can run the same build from a terminal.
- Module 1 installs CMake Tools in VS Code; CMake generates the build files for you, and CubeMX
  can also generate a CMake project.

## Related
- [[Makefile]]
- [[Build System]]
- [[Build Toolchain - Index]]

## Check yourself
- You edit `led.h`. Which files does the Makefile above rebuild? Would it without `led.h` in the rule?
- What do `$@`, `$<` and `$^` mean?
- Why is `clean` marked `.PHONY`?

## My notes


## Sources
- GNU Make manual (gnu.org/software/make/manual): rules, automatic variables, phony targets.
- `-MMD -MP`: GCC manual, preprocessor options.
