---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 1054f8ddfb3b
---
# LL_GPIO_DisablePinAnalogControl

**Disconnect analog switch to ADC input of several pins for a dedicated port.**

```c
void LL_GPIO_DisablePinAnalogControl(GPIO_TypeDef *GPIOx, uint32_t PinMask);
```

## Parameters
- `GPIOx`: GPIO Port
- `PinMask`: This parameter can be a combination of the following values: LL_GPIO_PIN_0 LL_GPIO_PIN_1 LL_GPIO_PIN_2 LL_GPIO_PIN_3 LL_GPIO_PIN_4 LL_GPIO_PIN_5 LL_GPIO_PIN_6 LL_GPIO_PIN_7 LL_GPIO_PIN_8 LL_GPIO_PIN_9 LL_GPIO_PIN_10 LL_GPIO_PIN_11 LL_GPIO_PIN_12 LL_GPIO_PIN_13 LL_GPIO_PIN_14 LL_GPIO_PIN_15 LL_GPIO_PIN_ALL

## Returns
None

## Registers it touches
- `ASCR` `ASCy`

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
