---
tags: [reference, function, ll, module-gpio]
status: stub
gen: bfba0426dbcc
---
# LL_GPIO_ReadInputPort

**Return full input data register value for a dedicated port.**

```c
uint32_t LL_GPIO_ReadInputPort(GPIO_TypeDef *GPIOx);
```

## Parameters
- `GPIOx`: GPIO Port

## Returns
Input data register value of port

## Registers it touches
- [[GPIOA_IDR]] (`IDR` `IDy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
