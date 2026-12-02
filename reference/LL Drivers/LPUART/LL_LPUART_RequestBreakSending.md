---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: dae295c1d00a
---
# LL_LPUART_RequestBreakSending

**Request Break sending**

```c
void LL_LPUART_RequestBreakSending(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_RQR.SBKRQ]] (`RQR` `SBKRQ`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
