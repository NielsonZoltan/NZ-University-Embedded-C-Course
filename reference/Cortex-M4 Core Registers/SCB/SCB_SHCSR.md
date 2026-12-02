---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 6fcd6972e686
---
# SCB_SHCSR

**System Handler Control and State Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x024` |
| Access | R/W |
| In C (CMSIS) | `SCB->SHCSR` |

## Bit fields
| Bits | Field |
|---|---|
| [18] | [[SCB_SHCSR.USGFAULTENA|USGFAULTENA]] |
| [17] | [[SCB_SHCSR.BUSFAULTENA|BUSFAULTENA]] |
| [16] | [[SCB_SHCSR.MEMFAULTENA|MEMFAULTENA]] |
| [15] | [[SCB_SHCSR.SVCALLPENDED|SVCALLPENDED]] |
| [14] | [[SCB_SHCSR.BUSFAULTPENDED|BUSFAULTPENDED]] |
| [13] | [[SCB_SHCSR.MEMFAULTPENDED|MEMFAULTPENDED]] |
| [12] | [[SCB_SHCSR.USGFAULTPENDED|USGFAULTPENDED]] |
| [11] | [[SCB_SHCSR.SYSTICKACT|SYSTICKACT]] |
| [10] | [[SCB_SHCSR.PENDSVACT|PENDSVACT]] |
| [8] | [[SCB_SHCSR.MONITORACT|MONITORACT]] |
| [7] | [[SCB_SHCSR.SVCALLACT|SVCALLACT]] |
| [3] | [[SCB_SHCSR.USGFAULTACT|USGFAULTACT]] |
| [1] | [[SCB_SHCSR.BUSFAULTACT|BUSFAULTACT]] |
| [0] | [[SCB_SHCSR.MEMFAULTACT|MEMFAULTACT]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
