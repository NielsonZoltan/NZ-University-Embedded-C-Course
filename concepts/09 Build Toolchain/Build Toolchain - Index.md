---
tags: [index, build]
status: index
gen: b197ee99e5c9
---
# Build Toolchain - Index

How source code becomes a binary on the chip: preprocess, compile, assemble, link, convert, flash. Options are listed in reference/GCC Options and reference/Linker Options.

## Toolchain
- [[Toolchain]]: The set of programs that build code for a target: compiler, assembler, linker, binary tools, debugger
- [[Cross-Compiler]]: A compiler running on one machine (your PC) that produces code for another CPU (the STM32's ARM core)
- [[ARM GNU Toolchain]]: GCC, binutils, newlib and GDB targeting bare-metal ARM: arm, no OS, embedded ABI
- [[GCC]]: The GNU Compiler Collection, the compiler behind STM32CubeIDE
- [[Clang]]: The LLVM C compiler, an alternative to GCC with excellent diagnostics
- [[Compiler]]: Translates C into assembly or machine code
- [[Assembler]]: Translates assembly language into machine code in an object file
- [[Linker]]: Combines object files and libraries into one executable, assigning final addresses
- [[Binutils]]: GNU binary tools: as, ld, objcopy, objdump, nm, size, readelf, addr2line
- [[EABI]]: Embedded Application Binary Interface: ARM's rules for calling conventions and object files

## Stages
- [[Compilation Stages]]: Preprocess (.i), compile (.s), assemble (.o), link (.elf)
- [[Object File]]: Machine code for one translation unit with unresolved references to other files (.o)
- [[Static Library]]: An archive (.a) of object files the linker pulls from as needed
- [[ar]]: The archiver that builds static libraries
- [[Symbol]]: A named function or variable that the linker connects across files
- [[Symbol Table]]: The list of symbols an object file defines and needs
- [[Symbol Resolution]]: The linker matching each undefined reference to a definition
- [[Undefined Reference Error]]: A linker error: something was declared and used but its definition wasn't linked in
- [[Multiple Definition Error]]: A linker error: the same symbol is defined in two object files, often a variable defined in a header
- [[Weak Symbol]]: A symbol the linker uses only if no strong definition exists
- [[Relocation]]: The linker fixing up addresses in code once it knows where everything goes
- [[Link-Time Optimisation]]: Optimising across files at link time (-flto)
- [[Garbage Collection of Sections]]: -ffunction-sections, -fdata-sections and --gc-sections let the linker drop unused functions

## Outputs
- [[ELF File]]: The linker's output: code, data, addresses and debug info
- [[Hex File]]: A text file of data plus addresses, for programmers and bootloaders
- [[Binary File]]: Raw bytes with no addresses; you give the start address when flashing
- [[Map File]]: The linker's report of where every symbol and section went, and how big each is
- [[Flash Usage]]: Code size: text + data from arm-none-eabi-size
- [[RAM Usage]]: Data + bss, plus stack and heap
- [[Debug Information]]: Data in the ELF (from -g) that maps machine code back to source lines and variables
- [[objcopy]]: Converts ELF to hex or binary
- [[objdump]]: Disassembles object files, so you can see the instructions the compiler generated
- [[nm]]: Lists the symbols in an object or ELF file
- [[size (tool)]]: Prints text, data and bss sizes of an ELF
- [[addr2line]]: Turns a code address (e.g
- [[readelf]]: Shows the sections, segments and headers of an ELF file
- [[Disassembly]]: Machine code shown as assembly instructions

## Build systems
- [[Build System]]: Tools that work out what to rebuild and run the compiler: make, CMake, Ninja, IDE builders
- [[Make]]: Builds targets from rules in a Makefile, rebuilding only what changed
- [[Makefile]]: The rules file for make: targets, dependencies and recipes
- [[CMake]]: Generates build files (Makefiles, Ninja) from a CMakeLists.txt
- [[Ninja]]: A small, fast build tool usually driven by CMake
- [[Incremental Build]]: Rebuilding only the files affected by a change
- [[Clean Build]]: Deleting build outputs and building everything from scratch
- [[Build Configuration]]: A named set of settings, typically Debug (-O0/-Og, -g) and Release (-O2/-Os)
- [[Compiler Flags]]: Options passed to the compiler: warnings, optimisation, target CPU, defines, include paths
- [[Target CPU Flags]]: -mcpu=cortex-m4 -mthumb -mfpu=fpv4-sp-d16 -mfloat-abi=hard for the STM32L412
- [[Float ABI]]: How floats are passed: soft (no FPU), softfp (FPU, integer registers), hard (FPU registers)
- [[Specs File]]: GCC spec files like nano.specs and nosys.specs that pick libraries and startup behaviour
- [[Reproducible Build]]: Building the same source always gives byte-identical output

## Related
- [[Firmware - Map]]
