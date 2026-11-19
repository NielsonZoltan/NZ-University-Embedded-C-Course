---
tags: [reference, function, ll, module-usart]
status: stub
gen: fc3f4f6f7acf
---
# LL_USART_IsEnabledDMADeactOnRxErr

**Indicate if DMA Disabling on Reception Error is disabled**

```c
uint32_t LL_USART_IsEnabledDMADeactOnRxErr(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR3.DDRE]] (`CR3` `DDRE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
