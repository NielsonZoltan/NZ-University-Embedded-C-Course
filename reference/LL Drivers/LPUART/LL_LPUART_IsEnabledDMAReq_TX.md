---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 38864d1e8b1e
---
# LL_LPUART_IsEnabledDMAReq_TX

**Check if DMA Mode is enabled for transmission**

```c
uint32_t LL_LPUART_IsEnabledDMAReq_TX(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR3.DMAT]] (`CR3` `DMAT`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
