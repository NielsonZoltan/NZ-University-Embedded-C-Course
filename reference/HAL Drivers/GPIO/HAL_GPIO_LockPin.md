---
tags: [reference, function, hal, module-gpio]
status: stub
gen: 9906a2afed5d
---
# HAL_GPIO_LockPin

**Lock GPIO Pins configuration registers.**

```c
HAL_StatusTypeDef HAL_GPIO_LockPin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin);
```

## Parameters
- `GPIOx`: where x can be (A..H) to select the GPIO peripheral for STM32L4 family
- `GPIO_Pin`: specifies the port bits to be locked. This parameter can be any combination of GPIO_PIN_x where x can be (0..15).

## Returns
None

## Notes from ST
- The locked registers are GPIOx_MODER, GPIOx_OTYPER, GPIOx_OSPEEDR, GPIOx_PUPDR, GPIOx_AFRL and GPIOx_AFRH.
- The configuration of the locked GPIO pins can no longer be modified until the next reset.

## Related
- [[HAL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_gpio.c`
