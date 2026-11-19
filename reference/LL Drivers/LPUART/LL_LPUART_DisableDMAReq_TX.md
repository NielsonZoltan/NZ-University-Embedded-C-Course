---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: ba4183832f26
---
# LL_LPUART_DisableDMAReq_TX

**Disable DMA Mode for transmission**

```c
void LL_LPUART_DisableDMAReq_TX(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.DMAT]] (`CR3` `DMAT`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
