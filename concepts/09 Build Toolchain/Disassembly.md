---
tags: [concept, build, group-outputs]
status: seed
---
# Disassembly

## The idea
Machine code shown as assembly instructions.

The CPU runs binary instruction words. A disassembler turns them back into readable assembly
(mnemonics like `LDR`, `STR`, `ADDS`, `B`), so you can see exactly what the compiler made of
your C.

```sh
arm-none-eabi-objdump -d -S app.elf > app.lst   # -S interleaves source (needs -g)
```

A toggle of PB3 at `-O2` might come out like:

```
ldr   r2, =0x48000400   @ GPIOB base
ldr   r3, [r2, #20]     @ read ODR (offset 0x14)
eor   r3, r3, #8        @ XOR bit 3
str   r3, [r2, #20]     @ write ODR back
```

That's a read-modify-write in three steps: an interrupt between the `ldr` and the `str` that also
writes ODR will have its change lost. The disassembly makes that visible.

## Why it matters
- Settles arguments about what the compiler did: was the variable kept in a register (missing
  [[volatile]])? Was the loop removed? Is this operation [[Atomic Operation|atomic]]?
- [[HardFault Analysis]] gives you a faulting PC address; the disassembly tells you which
  instruction, and so which line, it was.
- Shows the cost of code: a `double` operation becomes a call to a library routine on the
  Cortex-M4 (its FPU is single precision only).

## In our designs
- In CubeIDE: Window → Show View → Disassembly while debugging, and you can step one instruction
  at a time.
- Compare `-O0` and `-O2` output for the same function to see why debugging optimised code jumps
  around.
- The [[Thumb-2 Instruction Set - Index]] notes explain each instruction you'll see.

## Related
- [[objdump]]
- [[Assembly Language]]
- [[Build Toolchain - Index]]

## Check yourself
- Which objdump option interleaves C source with the assembly, and what build option does it need?
- Look at the disassembly of `count++` on a global. How many instructions is it, and why isn't it atomic?
- Given a fault PC of `0x08000a2e`, how do you find the C line?

## My notes


## Sources
- objdump options: GNU binutils manual.
- GPIOB base address `0x48000400` and ODR offset `0x14`: RM0394 (memory map and GPIO register map); also in [[STM32L412 Register Map]].
- Thumb-2 instructions: ARMv7-M Architecture Reference Manual (ARM DDI 0403), PM0214.
