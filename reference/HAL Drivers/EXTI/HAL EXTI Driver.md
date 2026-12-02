---
tags: [reference, index, hal, module-exti]
status: stub
gen: 78ecacea15f3
---
# HAL EXTI Driver

ST's high-level **HAL** driver for EXTI. Source files: `stm32l4xx_hal_exti*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_EXTI_ClearConfigLine]] | Clear whole configuration of a dedicated Exti line. |
| [[HAL_EXTI_ClearPending]] | Clear interrupt pending bit of a dedicated line. |
| [[HAL_EXTI_GenerateSWI]] | Generate a software interrupt for a dedicated line. |
| [[HAL_EXTI_GetConfigLine]] | Get configuration of a dedicated Exti line. |
| [[HAL_EXTI_GetHandle]] | Store line number as handle private field. |
| [[HAL_EXTI_GetPending]] | Get interrupt pending bit of a dedicated line. |
| [[HAL_EXTI_IRQHandler]] | Handle EXTI interrupt request. |
| [[HAL_EXTI_RegisterCallback]] | Register callback for a dedicated Exti line. |
| [[HAL_EXTI_SetConfigLine]] | Set configuration of a dedicated Exti line. |

## Related
- [[EXTI]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
