---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 9bac9f09ecb2
---
# LL_LPUART_EnableFIFO

**FIFO Mode Enable**

```c
void LL_LPUART_EnableFIFO(USART_TypeDef *LPUARTx);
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
