---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 74cbb9b8f66f
---
# LL_LPUART_IsActiveFlag_RXNE_RXFNE

**Check if the LPUART Read Data Register or LPUART RX FIFO Not Empty Flag is set or not**

```c
uint32_t LL_LPUART_IsActiveFlag_RXNE_RXFNE(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_ISR]] (`ISR` `RXNE_RXFNE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
