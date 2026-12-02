---
tags: [reference, function, hal, module-usart]
status: stub
gen: b2c2e83f1ce6
---
# HAL_USART_GetState

**Return the USART handle state.**

```c
HAL_USART_StateTypeDef HAL_USART_GetState(const USART_HandleTypeDef *husart);
```

## Parameters
- `husart`: pointer to a USART_HandleTypeDef structure that contains the configuration information for the specified USART.

## Returns
USART handle state

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
