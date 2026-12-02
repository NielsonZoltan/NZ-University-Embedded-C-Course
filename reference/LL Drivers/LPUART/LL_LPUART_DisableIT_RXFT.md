---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 704d7ef9feae
---
# LL_LPUART_DisableIT_RXFT

**Disable RX FIFO Threshold Interrupt**

```c
void LL_LPUART_DisableIT_RXFT(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3]] (`CR3` `RXFTIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
