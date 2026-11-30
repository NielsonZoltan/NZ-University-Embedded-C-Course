---
tags: [concept, cortex-m, group-exceptions]
status: seed
---
# HardFault

## The idea
The catch-all fault: bad memory access, invalid instruction, or an escalated fault.

The Cortex-M4 has three specific fault exceptions (MemManage, BusFault, UsageFault) but they are
**disabled by default**. When disabled, or when a fault happens inside a fault handler, the fault
**escalates** to HardFault. So in practice almost every crash lands in `HardFault_Handler`, which
in CubeMX-generated code is `while (1) {}`: the program just stops.

Common causes in C:
- Dereferencing a NULL or garbage pointer (reading an unmapped address → BusFault).
- Calling through a bad function pointer, or a function pointer with bit 0 clear
  (→ UsageFault "INVSTATE").
- [[Stack]] overflow that wipes a return address, so a return jumps to nonsense.
- Unaligned `LDRD`/`LDM`, e.g. through a packed struct.
- Integer divide by zero, if `DIV_0_TRP` is enabled (off by default: result is 0).
- Using the FPU before it's enabled in `SystemInit`.

## Why it matters
A HardFault is a symptom, not a cause. The fault status registers (CFSR, HFSR, MMFAR, BFAR) and
the stacked PC tell you exactly which instruction failed and why; see [[HardFault Analysis]].
Never "fix" one by changing code until it goes away; find the instruction first.

## In our designs
- Enable the separate fault handlers early in `main` so you get a more specific exception:
  `SCB->SHCSR |= SCB_SHCSR_MEMFAULTENA_Msk | SCB_SHCSR_BUSFAULTENA_Msk | SCB_SHCSR_USGFAULTENA_Msk;`
- CubeIDE has a **Fault Analyzer** view that decodes the registers when the debugger stops in a
  fault handler.
- In shipped firmware, the fault handler should log what it can and reset (or let the
  [[Independent Watchdog]] do it), not spin forever.

## Related
- [[HardFault Analysis]]
- [[Fault Status Registers]]
- [[ARM Cortex-M - Index]]

## Check yourself
- Why do most faults end up as HardFault rather than BusFault or UsageFault?
- Name four bugs in C code that cause a HardFault.
- What does "escalation" mean here?

## My notes


## Sources
- Fault types, escalation, SHCSR, CFSR/HFSR/MMFAR/BFAR, DIV_0_TRP: PM0214, "Fault handling" and "System control block".
- CubeIDE Fault Analyzer: STM32CubeIDE user guide (UM2609).
