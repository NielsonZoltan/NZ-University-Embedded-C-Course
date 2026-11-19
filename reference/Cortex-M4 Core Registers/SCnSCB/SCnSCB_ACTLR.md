---
tags: [reference, register, cortex-m4, scnscb]
status: stub
gen: 86a7b19d6d8e
---
# SCnSCB_ACTLR

**Auxiliary Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCnSCB|SCnSCB]] |
| Offset | `0x008` |
| Access | R/W |
| In C (CMSIS) | `SCnSCB->ACTLR` |

## Bit fields
| Bits | Field |
|---|---|
| [9] | [[SCnSCB_ACTLR.DISOOFP|DISOOFP]] |
| [8] | [[SCnSCB_ACTLR.DISFPCA|DISFPCA]] |
| [2] | [[SCnSCB_ACTLR.DISFOLD|DISFOLD]] |
| [1] | [[SCnSCB_ACTLR.DISDEFWBUF|DISDEFWBUF]] |
| [0] | [[SCnSCB_ACTLR.DISMCYCINT|DISMCYCINT]] |

## Related
- [[Cortex-M4 SCnSCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
