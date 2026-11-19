---
tags: [reference, function, ll, module-usart]
status: stub
gen: c70237cf1cb6
---
# LL_USART_IsEnabledDMAReq_TX

**Check if DMA Mode is enabled for transmission**

```c
uint32_t LL_USART_IsEnabledDMAReq_TX(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR3.DMAT]] (`CR3` `DMAT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
