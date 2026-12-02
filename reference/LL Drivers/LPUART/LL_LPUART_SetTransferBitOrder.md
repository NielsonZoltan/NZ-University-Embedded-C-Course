---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: f7a6d5a975c9
---
# LL_LPUART_SetTransferBitOrder

**Configure transfer bit order (either Less or Most Significant Bit First)**

```c
void LL_LPUART_SetTransferBitOrder(USART_TypeDef *LPUARTx, uint32_t BitOrder);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `BitOrder`: This parameter can be one of the following values: LL_LPUART_BITORDER_LSBFIRST LL_LPUART_BITORDER_MSBFIRST

## Returns
None

## Notes from ST
- MSB First means data is transmitted/received with the MSB first, following the start bit. LSB First means data is transmitted/received with data bit 0 first, following the start bit.

## Registers it touches
- [[LPUART1_CR2.MSBFIRST]] (`CR2` `MSBFIRST`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
