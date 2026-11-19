---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 97e11f77a8a2
---
# SCB_CCR

**Configuration Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x014` |
| Access | R/W |
| In C (CMSIS) | `SCB->CCR` |

## Bit fields
| Bits | Field |
|---|---|
| [9] | [[SCB_CCR.STKALIGN|STKALIGN]] |
| [8] | [[SCB_CCR.BFHFNMIGN|BFHFNMIGN]] |
| [4] | [[SCB_CCR.DIV_0_TRP|DIV_0_TRP]] |
| [3] | [[SCB_CCR.UNALIGN_TRP|UNALIGN_TRP]] |
| [1] | [[SCB_CCR.USERSETMPEND|USERSETMPEND]] |
| [0] | [[SCB_CCR.NONBASETHRDENA|NONBASETHRDENA]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
