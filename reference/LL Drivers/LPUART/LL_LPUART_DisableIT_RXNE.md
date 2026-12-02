---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: fe7561aa636a
---
# LL_LPUART_DisableIT_RXNE

**Disable RX Not Empty Interrupt**

```c
void LL_LPUART_DisableIT_RXNE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.RXNEIE]] (`CR1` `RXNEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
