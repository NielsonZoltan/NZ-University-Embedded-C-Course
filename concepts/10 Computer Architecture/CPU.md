---
tags: [concept, architecture, group-cpu]
status: seed
---
# CPU

## The idea
Fetches, decodes and executes instructions.

The CPU (the "core") repeats one loop forever:
1. **Fetch** the instruction at the address in the program counter (PC).
2. **Decode** it: which operation, which registers.
3. **Execute** it in the ALU (or load/store unit), write the result, and move the PC on (or jump).

It works on a small set of fast **registers** inside the core. On a Cortex-M these are R0-R12
(general purpose), SP (R13, stack pointer), LR (R14, link register: the return address),
PC (R15), and xPSR (flags like zero/negative/carry, plus the current exception number).
Everything else (variables, peripherals) is reached through loads and stores to memory addresses.

A **microcontroller** is a CPU plus flash, RAM, clocks and peripherals on one chip. A
microprocessor (like your PC's) leaves memory and most peripherals outside.

## Why it matters
Understanding the core turns C into something concrete: a local variable is (ideally) a register,
a global is a load and a store, a function call saves LR, an interrupt saves registers on the
[[Stack]]. That's what makes [[volatile]], [[Atomic Operation|atomicity]] and
[[HardFault Analysis]] make sense.

## In our designs
- The STM32L412's core is an [[ARM Cortex-M4]] at up to 80 MHz.
- The STM32N6 on the MONK module has a Cortex-M55, a much faster core with caches and vector
  (Helium) instructions, plus a separate neural-network accelerator.
- In the CubeIDE debugger, the Registers view shows R0-R15 and xPSR live.

## Related
- [[Instruction Set Architecture]]
- [[Pipeline]]
- [[Computer Architecture - Index]]

## Check yourself
- What do SP, LR and PC hold?
- What's the difference between a microcontroller and a microprocessor?
- Why does reading a global variable take a load instruction but a local often doesn't?

## My notes


## Sources
- Cortex-M4 core registers: PM0214 (STM32 Cortex-M4 MCUs and MPUs programming manual), "Core registers".
- STM32L412 maximum frequency: STM32L412xx datasheet (DS on st.com), features page.
