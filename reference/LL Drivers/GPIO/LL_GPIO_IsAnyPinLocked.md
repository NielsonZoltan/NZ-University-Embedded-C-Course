---
tags: [reference, function, ll, module-gpio]
status: stub
gen: d9dfab0e009b
---
# LL_GPIO_IsAnyPinLocked

**Return 1 if one of the pin of a dedicated port is locked. else return 0.**

```c
uint32_t LL_GPIO_IsAnyPinLocked(GPIO_TypeDef *GPIOx);
```

## Parameters
- `GPIOx`: GPIO Port

## Returns
State of bit (1 or 0).

## Registers it touches
- [[GPIOA_LCKR.LCKK]] (`LCKR` `LCKK`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
