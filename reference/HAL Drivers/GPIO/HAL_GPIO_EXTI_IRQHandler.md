---
tags: [reference, function, hal, module-gpio]
status: stub
gen: 8748893d8692
---
# HAL_GPIO_EXTI_IRQHandler

**Handle EXTI interrupt request.**

```c
void HAL_GPIO_EXTI_IRQHandler(uint16_t GPIO_Pin);
```

## Parameters
- `GPIO_Pin`: Specifies the port pin connected to corresponding EXTI line.

## Returns
None

## Related
- [[HAL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_gpio.c`
