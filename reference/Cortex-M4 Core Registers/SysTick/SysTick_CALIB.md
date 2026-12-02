---
tags: [reference, register, cortex-m4, systick]
status: stub
gen: 35cb92a6278b
---
# SysTick_CALIB

**SysTick Calibration Register**

| | |
|---|---|
| Block | [[Cortex-M4 SysTick|SysTick]] |
| Offset | `0x00C` |
| Access | R/ |
| In C (CMSIS) | `SysTick->CALIB` |

## Bit fields
| Bits | Field |
|---|---|
| [31] | [[SysTick_CALIB.NOREF|NOREF]] |
| [30] | [[SysTick_CALIB.SKEW|SKEW]] |
| [23:0] | [[SysTick_CALIB.TENMS|TENMS]] |

## Related
- [[Cortex-M4 SysTick]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
