---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 4f0d245bac41
---
# LL_LPUART_SetTXFIFOThreshold

**Configure TX FIFO Threshold**

```c
void LL_LPUART_SetTXFIFOThreshold(USART_TypeDef *LPUARTx, uint32_t Threshold);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Threshold`: This parameter can be one of the following values: LL_LPUART_FIFOTHRESHOLD_1_8 LL_LPUART_FIFOTHRESHOLD_1_4 LL_LPUART_FIFOTHRESHOLD_1_2 LL_LPUART_FIFOTHRESHOLD_3_4 LL_LPUART_FIFOTHRESHOLD_7_8 LL_LPUART_FIFOTHRESHOLD_8_8

## Returns
None

## Registers it touches
- [[LPUART1_CR3]] (`CR3` `TXFTCFG`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
