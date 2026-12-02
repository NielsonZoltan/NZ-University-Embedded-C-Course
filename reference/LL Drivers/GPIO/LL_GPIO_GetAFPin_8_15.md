---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 7089c1d19154
---
# LL_GPIO_GetAFPin_8_15

**Return gpio alternate function of a dedicated pin from 8 to 15 for a dedicated port.**

```c
uint32_t LL_GPIO_GetAFPin_8_15(GPIO_TypeDef *GPIOx, uint32_t Pin);
```

## Parameters
- `GPIOx`: GPIO Port
- `Pin`: This parameter can be one of the following values: LL_GPIO_PIN_8 LL_GPIO_PIN_9 LL_GPIO_PIN_10 LL_GPIO_PIN_11 LL_GPIO_PIN_12 LL_GPIO_PIN_13 LL_GPIO_PIN_14 LL_GPIO_PIN_15

## Returns
Returned value can be one of the following values:

## Notes from ST
- Possible values are from AF0 to AF15 depending on target.

## Registers it touches
- [[GPIOA_AFRH]] (`AFRH` `AFSELy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
