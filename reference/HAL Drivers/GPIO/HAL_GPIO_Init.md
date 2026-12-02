---
tags: [reference, function, hal, module-gpio]
status: stub
gen: 976fc324a683
---
# HAL_GPIO_Init

**Initialize the GPIOx peripheral according to the specified parameters in the GPIO_Init.**

```c
void HAL_GPIO_Init(GPIO_TypeDef *GPIOx, GPIO_InitTypeDef *GPIO_Init);
```

## Parameters
- `GPIOx`: where x can be (A..H) to select the GPIO peripheral for STM32L4 family
- `GPIO_Init`: pointer to a GPIO_InitTypeDef structure that contains the configuration information for the specified GPIO peripheral.

## Returns
None

## Related
- [[HAL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_gpio.c`
