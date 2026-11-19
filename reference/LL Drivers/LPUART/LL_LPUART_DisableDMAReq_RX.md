---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: a3ec147c3efc
---
# LL_LPUART_DisableDMAReq_RX

**Disable DMA Mode for reception**

```c
void LL_LPUART_DisableDMAReq_RX(USART_TypeDef *LPUARTx);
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
