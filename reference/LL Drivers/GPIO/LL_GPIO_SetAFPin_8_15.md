---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 382cef275ef8
---
# LL_GPIO_SetAFPin_8_15

**Configure gpio alternate function of a dedicated pin from 8 to 15 for a dedicated port.**

```c
void LL_GPIO_SetAFPin_8_15(GPIO_TypeDef *GPIOx, uint32_t Pin, uint32_t Alternate);
```

## Parameters
- `GPIOx`: GPIO Port
- `Pin`: This parameter can be one of the following values: LL_GPIO_PIN_8 LL_GPIO_PIN_9 LL_GPIO_PIN_10 LL_GPIO_PIN_11 LL_GPIO_PIN_12 LL_GPIO_PIN_13 LL_GPIO_PIN_14 LL_GPIO_PIN_15
- `Alternate`: This parameter can be one of the following values: LL_GPIO_AF_0 LL_GPIO_AF_1 LL_GPIO_AF_2 LL_GPIO_AF_3 LL_GPIO_AF_4 LL_GPIO_AF_5 LL_GPIO_AF_6 LL_GPIO_AF_7 LL_GPIO_AF_8 LL_GPIO_AF_9 LL_GPIO_AF_10 LL_GPIO_AF_11 LL_GPIO_AF_12 LL_GPIO_AF_13 LL_GPIO_AF_14 LL_GPIO_AF_15

## Returns
None

## Notes from ST
- Possible values are from AF0 to AF15 depending on target.
- Warning: only one pin can be passed as parameter.

## Registers it touches
- [[GPIOA_AFRH]] (`AFRH` `AFSELy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
