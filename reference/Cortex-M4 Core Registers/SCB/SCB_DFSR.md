---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 15fceabc4ce7
---
# SCB_DFSR

**Debug Fault Status Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x030` |
| Access | R/W |
| In C (CMSIS) | `SCB->DFSR` |

## Bit fields
| Bits | Field |
|---|---|
| [4] | [[SCB_DFSR.EXTERNAL|EXTERNAL]] |
| [3] | [[SCB_DFSR.VCATCH|VCATCH]] |
| [2] | [[SCB_DFSR.DWTTRAP|DWTTRAP]] |
| [1] | [[SCB_DFSR.BKPT|BKPT]] |
| [0] | [[SCB_DFSR.HALTED|HALTED]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
