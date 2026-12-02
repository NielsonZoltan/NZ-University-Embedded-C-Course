---
tags: [reference, function, hal, module-gpio]
status: stub
gen: e69314a2635f
---
# HAL_GPIO_ReadPin

**Read the specified input port pin.**

```c
GPIO_PinState HAL_GPIO_ReadPin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin);
```

## Parameters
- `GPIOx`: where x can be (A..H) to select the GPIO peripheral for STM32L4 family
- `GPIO_Pin`: specifies the port bit to read. This parameter can be any combination of GPIO_PIN_x where x can be (0..15).

## Returns
The input port pin value.

## Related
- [[HAL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_gpio.c`
