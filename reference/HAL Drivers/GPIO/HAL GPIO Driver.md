---
tags: [reference, index, hal, module-gpio]
status: stub
gen: 32ca7f667c32
---
# HAL GPIO Driver

ST's high-level **HAL** driver for GPIO. Source files: `stm32l4xx_hal_gpio*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_GPIO_DeInit]] | De-initialize the GPIOx peripheral registers to their default reset values. |
| [[HAL_GPIO_EXTI_Callback]] | EXTI line detection callback. |
| [[HAL_GPIO_EXTI_IRQHandler]] | Handle EXTI interrupt request. |
| [[HAL_GPIO_Init]] | Initialize the GPIOx peripheral according to the specified parameters in the GPIO_Init. |
| [[HAL_GPIO_LockPin]] | Lock GPIO Pins configuration registers. |
| [[HAL_GPIO_ReadPin]] | Read the specified input port pin. |
| [[HAL_GPIO_TogglePin]] | Toggle the specified GPIO pin. |
| [[HAL_GPIO_WritePin]] | Set or clear the selected data port bit. |

## Related
- [[GPIO]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
