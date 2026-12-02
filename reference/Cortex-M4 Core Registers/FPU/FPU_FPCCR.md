---
tags: [reference, register, cortex-m4, fpu]
status: stub
gen: fb1444b444b4
---
# FPU_FPCCR

**Floating-Point Context Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 FPU|FPU]] |
| Offset | `0x004` |
| Access | R/W |
| In C (CMSIS) | `FPU->FPCCR` |

## Bit fields
| Bits | Field |
|---|---|
| [31] | [[FPU_FPCCR.ASPEN|ASPEN]] |
| [30] | [[FPU_FPCCR.LSPEN|LSPEN]] |
| [8] | [[FPU_FPCCR.MONRDY|MONRDY]] |
| [6] | [[FPU_FPCCR.BFRDY|BFRDY]] |
| [5] | [[FPU_FPCCR.MMRDY|MMRDY]] |
| [4] | [[FPU_FPCCR.HFRDY|HFRDY]] |
| [3] | [[FPU_FPCCR.THREAD|THREAD]] |
| [1] | [[FPU_FPCCR.USER|USER]] |
| [0] | [[FPU_FPCCR.LSPACT|LSPACT]] |

## Related
- [[Cortex-M4 FPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
