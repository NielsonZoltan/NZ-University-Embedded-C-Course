---
tags: [reference, function, ll, module-usart]
status: stub
gen: 78595125e7d6
---
# LL_USART_GetTransferBitOrder

**Return transfer bit order (either Less or Most Significant Bit First)**

```c
uint32_t LL_USART_GetTransferBitOrder(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- MSB First means data is transmitted/received with the MSB first, following the start bit. LSB First means data is transmitted/received with data bit 0 first, following the start bit.

## Registers it touches
- [[USART1_CR2.MSBFIRST]] (`CR2` `MSBFIRST`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
