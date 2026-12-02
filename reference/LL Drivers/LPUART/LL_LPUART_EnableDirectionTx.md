---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 3cbae7b2300c
---
# LL_LPUART_EnableDirectionTx

**Transmitter Enable**

```c
void LL_LPUART_EnableDirectionTx(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.TE]] (`CR1` `TE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
