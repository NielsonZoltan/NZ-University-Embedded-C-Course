---
tags: [reference, function, hal, module-gpio]
status: stub
gen: e50457375dc6
---
# HAL_GPIO_WritePin

**Set or clear the selected data port bit.**

```c
void HAL_GPIO_WritePin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin, GPIO_PinState PinState);
```

## Parameters
- `GPIOx`: where x can be (A..H) to select the GPIO peripheral for STM32L4 family
- `GPIO_Pin`: specifies the port bit to be written. This parameter can be any combination of GPIO_PIN_x where x can be (0..15).
- `PinState`: specifies the value to be written to the selected bit. This parameter can be one of the GPIO_PinState enum values: GPIO_PIN_RESET: to clear the port pin GPIO_PIN_SET: to set the port pin

## Returns
None

## Notes from ST
- This function uses GPIOx_BSRR and GPIOx_BRR registers to allow atomic read/modify accesses. In this way, there is no risk of an IRQ occurring between the read and the modify access.

## Related
- [[HAL GPIO Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_gpio.c`
