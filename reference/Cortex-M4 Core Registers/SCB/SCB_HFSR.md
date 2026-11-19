---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 1f99ebb4b110
---
# SCB_HFSR

**HardFault Status Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x02C` |
| Access | R/W |
| In C (CMSIS) | `SCB->HFSR` |

## Bit fields
| Bits | Field |
|---|---|
| [31] | [[SCB_HFSR.DEBUGEVT|DEBUGEVT]] |
| [30] | [[SCB_HFSR.FORCED|FORCED]] |
| [1] | [[SCB_HFSR.VECTTBL|VECTTBL]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
