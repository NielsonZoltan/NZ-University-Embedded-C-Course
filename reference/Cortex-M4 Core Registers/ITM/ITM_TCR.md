---
tags: [reference, register, cortex-m4, itm]
status: stub
gen: 8380e9c07df5
---
# ITM_TCR

**Trace Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 ITM|ITM]] |
| Offset | `0xE80` |
| Access | R/W |
| In C (CMSIS) | `ITM->TCR` |

## Bit fields
| Bits | Field |
|---|---|
| [23] | [[ITM_TCR.BUSY|BUSY]] |
| [22:16] | [[ITM_TCR.TRACEBUSID|TRACEBUSID]] |
| [11:10] | [[ITM_TCR.GTSFREQ|GTSFREQ]] |
| [9:8] | [[ITM_TCR.TSPRESCALE|TSPRESCALE]] |
| [4] | [[ITM_TCR.SWOENA|SWOENA]] |
| [3] | [[ITM_TCR.DWTENA|DWTENA]] |
| [2] | [[ITM_TCR.SYNCENA|SYNCENA]] |
| [1] | [[ITM_TCR.TSENA|TSENA]] |
| [0] | [[ITM_TCR.ITMENA|ITMENA]] |

## Related
- [[Cortex-M4 ITM]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
