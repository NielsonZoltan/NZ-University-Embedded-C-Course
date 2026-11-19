---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 84ccdfbe6b18
---
# LL_GPIO_ReadOutputPort

**Return full output data register value for a dedicated port.**

```c
uint32_t LL_GPIO_ReadOutputPort(GPIO_TypeDef *GPIOx);
```

## Parameters
- `GPIOx`: GPIO Port

## Returns
Output data register value of port

## Registers it touches
- [[GPIOA_ODR]] (`ODR` `ODy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
