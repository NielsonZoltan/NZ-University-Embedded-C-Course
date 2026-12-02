---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: d1368fecfacf
---
# SCB_CFSR

**Configurable Fault Status Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x028` |
| Access | R/W |
| In C (CMSIS) | `SCB->CFSR` |

## Bit fields
| Bits | Field |
|---|---|
| [31:16] | [[SCB_CFSR.USGFAULTSR|USGFAULTSR]] |
| [15:8] | [[SCB_CFSR.BUSFAULTSR|BUSFAULTSR]] |
| [7:0] | [[SCB_CFSR.MEMFAULTSR|MEMFAULTSR]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
