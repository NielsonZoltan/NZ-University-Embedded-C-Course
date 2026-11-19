---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 3b2e9ad8a1cd
---
# LL_LPUART_SetRXFIFOThreshold

**Configure RX FIFO Threshold**

```c
void LL_LPUART_SetRXFIFOThreshold(USART_TypeDef *LPUARTx, uint32_t Threshold);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Threshold`: This parameter can be one of the following values: LL_LPUART_FIFOTHRESHOLD_1_8 LL_LPUART_FIFOTHRESHOLD_1_4 LL_LPUART_FIFOTHRESHOLD_1_2 LL_LPUART_FIFOTHRESHOLD_3_4 LL_LPUART_FIFOTHRESHOLD_7_8 LL_LPUART_FIFOTHRESHOLD_8_8

## Returns
None

## Registers it touches
- [[LPUART1_CR3]] (`CR3` `RXFTCFG`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
