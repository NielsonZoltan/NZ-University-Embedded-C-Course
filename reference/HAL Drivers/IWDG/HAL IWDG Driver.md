---
tags: [reference, index, hal, module-iwdg]
status: stub
gen: 35d012aa8cb8
---
# HAL IWDG Driver

ST's high-level **HAL** driver for IWDG. Source files: `stm32l4xx_hal_iwdg*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_IWDG_Init]] | Initialize the IWDG according to the specified parameters in the IWDG_InitTypeDef and start watchdog. Before exiting function, watchdog is refreshed in order to have correct time base. |
| [[HAL_IWDG_Refresh]] | Refresh the IWDG. |

## Related
- [[Independent Watchdog]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
