---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 35dcd0e86c15
---
# LL_LPUART_EnableDirectionRx

**Receiver Enable (Receiver is enabled and begins searching for a start bit)**

```c
void LL_LPUART_EnableDirectionRx(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.RE]] (`CR1` `RE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
