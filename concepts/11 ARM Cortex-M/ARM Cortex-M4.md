---
tags: [concept, cortex-m, group-family]
status: seed
---
# ARM Cortex-M4

## The idea
The STM32L412's core: 32-bit ARMv7E-M with DSP instructions and an optional single-precision FPU.

ARM designs the core; ST licenses it and builds the chip (memories, peripherals, clocks) around
it. What the Cortex-M4 brings:
- **Thumb-2 instruction set** (16- and 32-bit instructions mixed) for compact code.
- **3-stage [[Pipeline]]**, single-cycle 32-bit multiply, hardware divide.
- **DSP instructions**: single-cycle multiply-accumulate and SIMD (two 16-bit or four 8-bit
  operations in one instruction), useful for filters.
- **FPU** (optional; the "M4F"): single-precision `float` in hardware. `double` is still done in
  software.
- Built-in core peripherals at fixed addresses: [[NVIC]], [[SysTick]], SCB (system control),
  MPU (memory protection), and debug (DWT, ITM, FPB).

The family, roughly from small to big: Cortex-M0/M0+ (ARMv6-M), M3 (ARMv7-M), M4 and M7
(ARMv7E-M), M33 (ARMv8-M with TrustZone), M55/M85 (ARMv8.1-M with Helium vector instructions).

## Why it matters
Everything that's "ARM" rather than "ST" in your firmware comes from here: the
[[Exception (Cortex-M)|exception]] model, interrupt priorities, the [[Vector Table]] layout, fault
handling, and the CMSIS-Core functions (`__enable_irq`, `NVIC_EnableIRQ`, `SysTick_Config`). Those
work the same on any Cortex-M4 from any vendor.

## In our designs
- STM32L412KB: Cortex-M4 with FPU, up to 80 MHz. CubeIDE compiles with `-mcpu=cortex-m4
  -mfpu=fpv4-sp-d16 -mfloat-abi=hard`.
- Write `float` maths with `f` suffixes (`0.5f`, `sqrtf`) so it stays on the FPU.
- The MONK STM32N6 module uses a Cortex-M55: same exception model and CMSIS, plus caches,
  TrustZone and Helium, so most of what you learn on the M4 carries over.

## Related
- [[ARMv7-M]]
- [[Floating-Point Unit]]
- [[DSP Instructions]]
- [[ARM Cortex-M - Index]]

## Check yourself
- Which parts of the STM32L412 come from ARM and which from ST?
- Why is `x * 0.5` slower than `x * 0.5f` on the M4F?
- Name three core peripherals every Cortex-M4 has.

## My notes


## Sources
- Arm Cortex-M4 Technical Reference Manual (ARM DDI 0439); ARMv7-M Architecture Reference Manual (ARM DDI 0403).
- PM0214, STM32 Cortex-M4 MCUs and MPUs programming manual.
- `-mcpu`/`-mfpu`/`-mfloat-abi`: see [[GCC Options - ARM Target]].
