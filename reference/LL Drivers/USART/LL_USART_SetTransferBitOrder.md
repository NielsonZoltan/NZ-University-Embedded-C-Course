---
tags: [reference, function, ll, module-usart]
status: stub
gen: 497855cd8e1c
---
# LL_USART_SetTransferBitOrder

**Configure transfer bit order (either Less or Most Significant Bit First)**

```c
void LL_USART_SetTransferBitOrder(USART_TypeDef *USARTx, uint32_t BitOrder);
```

## Parameters
- `USARTx`: USART Instance
- `BitOrder`: This parameter can be one of the following values: LL_USART_BITORDER_LSBFIRST LL_USART_BITORDER_MSBFIRST

## Returns
None

## Notes from ST
- MSB First means data is transmitted/received with the MSB first, following the start bit. LSB First means data is transmitted/received with data bit 0 first, following the start bit.

## Registers it touches
- [[USART1_CR2.MSBFIRST]] (`CR2` `MSBFIRST`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
