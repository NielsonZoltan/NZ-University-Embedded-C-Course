---
tags: [reference, function, ll, module-gpio]
status: stub
gen: c738d700f496
---
# LL_GPIO_SetPinSpeed

**Configure gpio speed for a dedicated pin on dedicated port.**

```c
void LL_GPIO_SetPinSpeed(GPIO_TypeDef *GPIOx, uint32_t Pin, uint32_t Speed);
```

## Parameters
- `GPIOx`: GPIO Port
- `Pin`: This parameter can be one of the following values: LL_GPIO_PIN_0 LL_GPIO_PIN_1 LL_GPIO_PIN_2 LL_GPIO_PIN_3 LL_GPIO_PIN_4 LL_GPIO_PIN_5 LL_GPIO_PIN_6 LL_GPIO_PIN_7 LL_GPIO_PIN_8 LL_GPIO_PIN_9 LL_GPIO_PIN_10 LL_GPIO_PIN_11 LL_GPIO_PIN_12 LL_GPIO_PIN_13 LL_GPIO_PIN_14 LL_GPIO_PIN_15
- `Speed`: This parameter can be one of the following values: LL_GPIO_SPEED_FREQ_LOW LL_GPIO_SPEED_FREQ_MEDIUM LL_GPIO_SPEED_FREQ_HIGH LL_GPIO_SPEED_FREQ_VERY_HIGH

## Returns
None

## Notes from ST
- I/O speed can be Low, Medium, Fast or High speed.
- Warning: only one pin can be passed as parameter.
- Refer to datasheet for frequency specifications and the power supply and load conditions for each speed.

## Registers it touches
- [[GPIOA_OSPEEDR]] (`OSPEEDR` `OSPEEDy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
