---
tags: [reference, function, ll, module-usart]
status: stub
gen: 4a7447203815
---
# LL_USART_SetTXFIFOThreshold

**Configure TX FIFO Threshold**

```c
void LL_USART_SetTXFIFOThreshold(USART_TypeDef *USARTx, uint32_t Threshold);
```

## Parameters
- `USARTx`: USART Instance
- `Threshold`: This parameter can be one of the following values: LL_USART_FIFOTHRESHOLD_1_8 LL_USART_FIFOTHRESHOLD_1_4 LL_USART_FIFOTHRESHOLD_1_2 LL_USART_FIFOTHRESHOLD_3_4 LL_USART_FIFOTHRESHOLD_7_8 LL_USART_FIFOTHRESHOLD_8_8

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3]] (`CR3` `TXFTCFG`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
