---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: c3f6226f7330
---
# LL_LPUART_EnableDMAReq_RX

**Enable DMA Mode for reception**

```c
void LL_LPUART_EnableDMAReq_RX(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.DMAR]] (`CR3` `DMAR`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
