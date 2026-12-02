---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 4b013f253c9d
---
# LL_GPIO_LockPin

**Lock configuration of several pins for a dedicated port.**

```c
void LL_GPIO_LockPin(GPIO_TypeDef *GPIOx, uint32_t PinMask);
```

## Parameters
- `GPIOx`: GPIO Port
- `PinMask`: This parameter can be a combination of the following values: LL_GPIO_PIN_0 LL_GPIO_PIN_1 LL_GPIO_PIN_2 LL_GPIO_PIN_3 LL_GPIO_PIN_4 LL_GPIO_PIN_5 LL_GPIO_PIN_6 LL_GPIO_PIN_7 LL_GPIO_PIN_8 LL_GPIO_PIN_9 LL_GPIO_PIN_10 LL_GPIO_PIN_11 LL_GPIO_PIN_12 LL_GPIO_PIN_13 LL_GPIO_PIN_14 LL_GPIO_PIN_15 LL_GPIO_PIN_ALL

## Returns
None

## Notes from ST
- When the lock sequence has been applied on a port bit, the value of this port bit can no longer be modified until the next reset.
- Each lock bit freezes a specific configuration register (control and alternate function registers).

## Registers it touches
- [[GPIOA_LCKR.LCKK]] (`LCKR` `LCKK`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
