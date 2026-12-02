---
tags: [reference, function, ll, module-usart]
status: stub
gen: d3b90e8c1364
---
# LL_USART_EnableDMAReq_TX

**Enable DMA Mode for transmission**

```c
void LL_USART_EnableDMAReq_TX(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR3.DMAT]] (`CR3` `DMAT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
