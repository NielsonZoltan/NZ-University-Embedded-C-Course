---
tags: [reference, index, gcc-option]
status: stub
gen: 0530c7f9a33c
---
# GCC Options - ARM Target

gcc options: ARM Target. From `arm-none-eabi-gcc --help`.

| Option | What it does |
|---|---|
| [[gcc -mabi|-mabi=]] | Specify an ABI. |
| [[gcc -mabort-on-noreturn|-mabort-on-noreturn]] | Generate a call to abort if a noreturn function returns. |
| [[gcc -mapcs-frame|-mapcs-frame]] | Generate APCS conformant stack frames. |
| [[gcc -mapcs-reentrant|-mapcs-reentrant]] | Generate re-entrant, PIC code. |
| [[gcc -march|-march=]] | Specify the name of the target architecture. |
| [[gcc -marm|-marm]] | Generate code in 32 bit ARM state. |
| [[gcc -masm-syntax-unified|-masm-syntax-unified]] | Assume unified syntax for inline assembly code. |
| [[gcc -mbe32|-mbe32]] | When linking for big-endian targets, generate a legacy BE32 format image. |
| [[gcc -mbe8|-mbe8]] | When linking for big-endian targets, generate a BE8 format image. |
| [[gcc -mbig-endian|-mbig-endian]] | Assume target CPU is configured as big endian. |
| [[gcc -mbranch-cost|-mbranch-cost=]] | Cost to assume for a branch insn. |
| [[gcc -mbranch-protection|-mbranch-protection=]] | Use branch-protection features. |
| [[gcc -mcallee-super-interworking|-mcallee-super-interworking]] | Thumb: Assume non-static functions may be called from ARM code. |
| [[gcc -mcaller-super-interworking|-mcaller-super-interworking]] | Thumb: Assume function pointers may go to non- Thumb aware code. |
| [[gcc -mcmse|-mcmse]] | Specify that the compiler should target secure code as per ARMv8-M Security Extensions. |
| [[gcc -mcpu|-mcpu=]] | Specify the name of the target CPU. |
| [[gcc -mfdpic|-mfdpic]] | Enable Function Descriptor PIC mode. |
| [[gcc -mfix-cmse-cve-2021-35465|-mfix-cmse-cve-2021-35465]] | Mitigate issues with VLLDM on some M-profile devices (CVE-2021-35465). |
| [[gcc -mfix-cortex-a57-aes-1742098|-mfix-cortex-a57-aes-1742098]] | Mitigate issues with AES instructions on Cortex- A57 and Cortex-A72 (Arm erratum #1742098). |
| [[gcc -mfix-cortex-a72-aes-1655431|-mfix-cortex-a72-aes-1655431]] | Mitigate issues with AES instructions on Cortex- A57 and Cortex-A72 (Arm erratum #1655431). Same as -mfix-cortex-a57-aes-1742098. |
| [[gcc -mfix-cortex-m3-ldrd|-mfix-cortex-m3-ldrd]] | Avoid overlapping destination and address registers on LDRD instructions that may trigger Cortex-M3 errata. |
| [[gcc -mflip-thumb|-mflip-thumb]] | Switch ARM/Thumb modes on alternating functions for compiler testing. |
| [[gcc -mfloat-abi|-mfloat-abi=]] | Specify if floating point hardware should be used. |
| [[gcc -mfp16-format|-mfp16-format=]] | Specify the __fp16 floating-point format. |
| [[gcc -mfpu|-mfpu=]] | Specify the name of the target floating point hardware/format. |
| [[gcc -mgeneral-regs-only|-mgeneral-regs-only]] | Generate code which uses the core registers only (r0-r14). |
| [[gcc -mlittle-endian|-mlittle-endian]] | Assume target CPU is configured as little endian. |
| [[gcc -mlong-calls|-mlong-calls]] | Generate call insns as indirect calls, if necessary. |
| [[gcc -mpic-data-is-text-relative|-mpic-data-is-text-relative]] | Assume data segments are relative to text segment. |
| [[gcc -mpic-register|-mpic-register=]] | Specify the register to be used for PIC addressing. |
| [[gcc -mpoke-function-name|-mpoke-function-name]] | Store function names in object code. |
| [[gcc -mprint-tune-info|-mprint-tune-info]] | Print CPU tuning information as comment in assembler file. This is an option used only for regression testing of the compiler and not intended for ordinary use in compiling code. |
| [[gcc -mpure-code|-mpure-code]] | Do not allow constant data to be placed in code sections. |
| [[gcc -mrestrict-it|-mrestrict-it]] | Generate IT blocks appropriate for ARMv8. |
| [[gcc -msched-prolog|-msched-prolog]] | Permit scheduling of a function's prologue sequence. |
| [[gcc -msingle-pic-base|-msingle-pic-base]] | Do not load the PIC register in function prologues. |
| [[gcc -mslow-flash-data|-mslow-flash-data]] | Assume loading data from flash is slower than fetching instructions. |
| [[gcc -mstack-protector-guard-offset|-mstack-protector-guard-offset=]] | Use an immediate to offset from the TLS register. This option is for use with fstack- protector-guard=tls and not for use in user-land code. |
| [[gcc -mstack-protector-guard|-mstack-protector-guard=]] | Use given stack-protector guard. |
| [[gcc -mthumb-interwork|-mthumb-interwork]] | Support calls between Thumb and ARM instruction sets. |
| [[gcc -mthumb|-mthumb]] | Generate code for Thumb state. |
| [[gcc -mtls-dialect|-mtls-dialect=]] | Specify thread local storage scheme. |
| [[gcc -mtpcs-frame|-mtpcs-frame]] | Thumb: Generate (non-leaf) stack frames even if not needed. |
| [[gcc -mtpcs-leaf-frame|-mtpcs-leaf-frame]] | Thumb: Generate (leaf) stack frames even if not needed. |
| [[gcc -mtp|-mtp=]] | Specify how to access the thread pointer. |
| [[gcc -mtune|-mtune=]] | Tune code for the given processor. |
| [[gcc -munaligned-access|-munaligned-access]] | Enable unaligned word and halfword accesses to packed data. |
| [[gcc -mvectorize-with-neon-double|-mvectorize-with-neon-double]] | Use Neon double-word (rather than quad-word) registers for vectorization. |
| [[gcc -mvectorize-with-neon-quad|-mvectorize-with-neon-quad]] | Use Neon quad-word (rather than double-word) registers for vectorization. |
| [[gcc -mword-relocations|-mword-relocations]] | Only generate absolute relocations on word sized values. |

## Related
- [[GCC]]
- [[Compiler Flags]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
