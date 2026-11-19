---
tags: [reference, function, ll, module-gpio]
status: stub
gen: 77871188b373
---
# LL_GPIO_WriteOutputPort

**Write output data register for the port.**

```c
void LL_GPIO_WriteOutputPort(GPIO_TypeDef *GPIOx, uint32_t PortValue);
```

## Parameters
- `GPIOx`: GPIO Port
- `PortValue`: Level value for each pin of the port

## Returns
None

## Registers it touches
- [[GPIOA_ODR]] (`ODR` `ODy`)

## Related
- [[LL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_gpio.h`
