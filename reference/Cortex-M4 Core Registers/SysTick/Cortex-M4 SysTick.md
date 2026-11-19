---
tags: [reference, core-peripheral, cortex-m4, systick]
status: stub
gen: 9df1ac1ae6b0
---
# Cortex-M4 SysTick

The Cortex-M4 core's **SysTick** registers. Base: `SCS_BASE + 0x0010UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x000` | [[SysTick_CTRL|CTRL]] | R/W | SysTick Control and Status Register |
| `0x004` | [[SysTick_LOAD|LOAD]] | R/W | SysTick Reload Value Register |
| `0x008` | [[SysTick_VAL|VAL]] | R/W | SysTick Current Value Register |
| `0x00C` | [[SysTick_CALIB|CALIB]] | R/ | SysTick Calibration Register |

## Related
- [[Cortex-M4 Core Register Map]]
- [[SysTick]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
