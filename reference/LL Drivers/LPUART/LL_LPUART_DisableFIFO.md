---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: c6cdab4cdb0e
---
# LL_LPUART_DisableFIFO

**FIFO Mode Disable**

```c
void LL_LPUART_DisableFIFO(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1]] (`CR1` `FIFOEN`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
