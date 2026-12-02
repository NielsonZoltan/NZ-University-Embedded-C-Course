---
tags: [reference, register, cortex-m4, fpu]
status: stub
gen: c7571d00d987
---
# FPU_FPDSCR

**Floating-Point Default Status Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 FPU|FPU]] |
| Offset | `0x00C` |
| Access | R/W |
| In C (CMSIS) | `FPU->FPDSCR` |

## Bit fields
| Bits | Field |
|---|---|
| [26] | [[FPU_FPDSCR.AHP|AHP]] |
| [25] | [[FPU_FPDSCR.DN|DN]] |
| [24] | [[FPU_FPDSCR.FZ|FZ]] |
| [23:22] | [[FPU_FPDSCR.RMode|RMode]] |

## Related
- [[Cortex-M4 FPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
