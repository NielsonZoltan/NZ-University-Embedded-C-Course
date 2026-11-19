---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 764dd92f0451
---
# LL_LPUART_GetTransferBitOrder

**Return transfer bit order (either Less or Most Significant Bit First)**

```c
uint32_t LL_LPUART_GetTransferBitOrder(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- MSB First means data is transmitted/received with the MSB first, following the start bit. LSB First means data is transmitted/received with data bit 0 first, following the start bit.

## Registers it touches
- [[LPUART1_CR2.MSBFIRST]] (`CR2` `MSBFIRST`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
