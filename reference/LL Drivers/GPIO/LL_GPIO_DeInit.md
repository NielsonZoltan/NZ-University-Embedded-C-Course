---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 3a7983ad53bc
---
# LL_GPIO_DeInit

**De-initialize GPIO registers (Registers restored to their default values).**

```c
ErrorStatus LL_GPIO_DeInit(GPIO_TypeDef *GPIOx);
```

## Parameters
- `GPIOx`: GPIO Port

## Returns
An ErrorStatus enumeration value: - SUCCESS: GPIO registers are de-initialized - ERROR: Wrong GPIO Port

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.c`
