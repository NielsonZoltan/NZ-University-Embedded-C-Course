---
tags: [reference, register, cortex-m4, systick]
status: stub
gen: fd533d8340f4
---
# SysTick_CTRL

**SysTick Control and Status Register**

| | |
|---|---|
| Block | [[Cortex-M4 SysTick|SysTick]] |
| Offset | `0x000` |
| Access | R/W |
| In C (CMSIS) | `SysTick->CTRL` |

## Bit fields
| Bits | Field |
|---|---|
| [16] | [[SysTick_CTRL.COUNTFLAG|COUNTFLAG]] |
| [2] | [[SysTick_CTRL.CLKSOURCE|CLKSOURCE]] |
| [1] | [[SysTick_CTRL.TICKINT|TICKINT]] |
| [0] | [[SysTick_CTRL.ENABLE|ENABLE]] |

## Related
- [[Cortex-M4 SysTick]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
