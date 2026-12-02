---
tags: [reference, function, hal, module-usart]
status: stub
gen: e41cc1d71c46
---
# HAL_USART_Init

**Initialize the USART mode according to the specified parameters in the USART_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_USART_Init(USART_HandleTypeDef *husart);
```

## Parameters
- `husart`: USART handle.

## Returns
HAL status

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
