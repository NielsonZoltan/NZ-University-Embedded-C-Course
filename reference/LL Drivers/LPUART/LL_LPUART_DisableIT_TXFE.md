---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: bcc3b85f9acd
---
# LL_LPUART_DisableIT_TXFE

**Disable TX FIFO Empty Interrupt**

```c
void LL_LPUART_DisableIT_TXFE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `TXFEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
