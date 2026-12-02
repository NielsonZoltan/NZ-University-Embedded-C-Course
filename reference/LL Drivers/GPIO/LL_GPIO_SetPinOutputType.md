---
tags: [reference, function, ll, module-gpio]
status: stub
gen: c27f25325134
---
# LL_GPIO_SetPinOutputType

**Configure gpio output type for several pins on dedicated port.**

```c
void LL_GPIO_SetPinOutputType(GPIO_TypeDef *GPIOx, uint32_t PinMask, uint32_t OutputType);
```

## Parameters
- `GPIOx`: GPIO Port
- `PinMask`: This parameter can be a combination of the following values: LL_GPIO_PIN_0 LL_GPIO_PIN_1 LL_GPIO_PIN_2 LL_GPIO_PIN_3 LL_GPIO_PIN_4 LL_GPIO_PIN_5 LL_GPIO_PIN_6 LL_GPIO_PIN_7 LL_GPIO_PIN_8 LL_GPIO_PIN_9 LL_GPIO_PIN_10 LL_GPIO_PIN_11 LL_GPIO_PIN_12 LL_GPIO_PIN_13 LL_GPIO_PIN_14 LL_GPIO_PIN_15 LL_GPIO_PIN_ALL
- `OutputType`: This parameter can be one of the following values: LL_GPIO_OUTPUT_PUSHPULL LL_GPIO_OUTPUT_OPENDRAIN

## Returns
None

## Notes from ST
- Output type as to be set when gpio pin is in output or alternate modes. Possible type are Push-pull or Open-drain.

## Registers it touches
- [[GPIOA_OTYPER]] (`OTYPER` `OTy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
