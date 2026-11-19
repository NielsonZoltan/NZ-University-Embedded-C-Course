---
tags: [reference, register, cortex-m4, fpu]
status: stub
gen: 94bf3651c7b2
---
# FPU_MVFR1

**Media and VFP Feature Register 1**

| | |
|---|---|
| Block | [[Cortex-M4 FPU|FPU]] |
| Offset | `0x014` |
| Access | R/ |
| In C (CMSIS) | `FPU->MVFR1` |

## Bit fields
| Bits | Field |
|---|---|
| [31:28] | [[FPU_MVFR1.FMAC|FMAC]] |
| [27:24] | [[FPU_MVFR1.FPHP|FPHP]] |
| [7:4] | [[FPU_MVFR1.FPDNaN|FPDNaN]] |
| [3:0] | [[FPU_MVFR1.FPFtZ|FPFtZ]] |

## Related
- [[Cortex-M4 FPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
