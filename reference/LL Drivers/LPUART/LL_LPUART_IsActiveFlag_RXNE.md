---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: e709ffb500b7
---
# LL_LPUART_IsActiveFlag_RXNE

**Check if the LPUART Read Data Register Not Empty Flag is set or not**

```c
uint32_t LL_LPUART_IsActiveFlag_RXNE(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_ISR.RXNE]] (`ISR` `RXNE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
