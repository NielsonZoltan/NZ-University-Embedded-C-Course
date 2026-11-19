---
tags: [reference, function, ll, module-gpio]
status: stub
gen: fac198d7a7cb
---
# LL_GPIO_GetAFPin_0_7

**Return gpio alternate function of a dedicated pin from 0 to 7 for a dedicated port.**

```c
uint32_t LL_GPIO_GetAFPin_0_7(GPIO_TypeDef *GPIOx, uint32_t Pin);
```

## Parameters
- `GPIOx`: GPIO Port
- `Pin`: This parameter can be one of the following values: LL_GPIO_PIN_0 LL_GPIO_PIN_1 LL_GPIO_PIN_2 LL_GPIO_PIN_3 LL_GPIO_PIN_4 LL_GPIO_PIN_5 LL_GPIO_PIN_6 LL_GPIO_PIN_7

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[GPIOA_AFRL]] (`AFRL` `AFSELy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
