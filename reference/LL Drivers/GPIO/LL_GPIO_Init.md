---
tags: [reference, function, ll, module-gpio]
status: stub
gen: dfa9a8fa4819
---
# LL_GPIO_Init

**Initialize GPIO registers according to the specified parameters in GPIO_InitStruct.**

```c
ErrorStatus LL_GPIO_Init(GPIO_TypeDef *GPIOx, LL_GPIO_InitTypeDef *GPIO_InitStruct);
```

## Parameters
- `GPIOx`: GPIO Port
- `GPIO_InitStruct`: pointer to a @ref LL_GPIO_InitTypeDef structure that contains the configuration information for the specified GPIO peripheral.

## Returns
An ErrorStatus enumeration value: - SUCCESS: GPIO registers are initialized according to GPIO_InitStruct content - ERROR: Not applicable

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.c`
