---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 509ce84f1b79
---
# LL_GPIO_StructInit

**Set each @ref LL_GPIO_InitTypeDef field to default value.**

```c
void LL_GPIO_StructInit(LL_GPIO_InitTypeDef *GPIO_InitStruct);
```

## Parameters
- `GPIO_InitStruct`: pointer to a @ref LL_GPIO_InitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.c`
