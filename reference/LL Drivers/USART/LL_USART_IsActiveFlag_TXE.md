---
tags: [reference, function, ll, module-usart]
status: stub
gen: 6d565342a270
---
# LL_USART_IsActiveFlag_TXE

**Check if the USART Transmit Data Register Empty Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_TXE(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_ISR.TXE]] (`ISR` `TXE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
