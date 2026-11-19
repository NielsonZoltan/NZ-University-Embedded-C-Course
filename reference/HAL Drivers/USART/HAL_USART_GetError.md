---
tags: [reference, function, hal, module-usart]
status: stub
gen: 81c0b6a2b629
---
# HAL_USART_GetError

**Return the USART error code.**

```c
uint32_t HAL_USART_GetError(const USART_HandleTypeDef *husart);
```

## Parameters
- `husart`: pointer to a USART_HandleTypeDef structure that contains the configuration information for the specified USART.

## Returns
USART handle Error Code

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
