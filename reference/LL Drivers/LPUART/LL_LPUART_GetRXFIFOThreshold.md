---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: e58f051fa7fb
---
# LL_LPUART_GetRXFIFOThreshold

**Return RX FIFO Threshold Configuration**

```c
uint32_t LL_LPUART_GetRXFIFOThreshold(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR3]] (`CR3` `RXFTCFG`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
