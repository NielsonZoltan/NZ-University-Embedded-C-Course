---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: ff72e3926e73
---
# LL_LPUART_IsActiveFlag_TXFT

**Check if the LPUART TX FIFO Threshold Flag is set or not**

```c
uint32_t LL_LPUART_IsActiveFlag_TXFT(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_ISR]] (`ISR` `TXFT`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
