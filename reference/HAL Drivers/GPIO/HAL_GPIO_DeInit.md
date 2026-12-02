---
tags: [reference, function, hal, module-gpio]
status: stub
gen: d1865f59cf23
---
# HAL_GPIO_DeInit

**De-initialize the GPIOx peripheral registers to their default reset values.**

```c
void HAL_GPIO_DeInit(GPIO_TypeDef *GPIOx, uint32_t GPIO_Pin);
```

## Parameters
- `GPIOx`: where x can be (A..H) to select the GPIO peripheral for STM32L4 family
- `GPIO_Pin`: specifies the port bit to be written. This parameter can be any combination of GPIO_PIN_x where x can be (0..15).

## Returns
None

## Related
- [[HAL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_gpio.c`
