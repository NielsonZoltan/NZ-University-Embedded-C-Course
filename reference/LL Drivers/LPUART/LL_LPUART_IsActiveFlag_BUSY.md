---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: a1f4e8d793b8
---
# LL_LPUART_IsActiveFlag_BUSY

**Check if the LPUART Busy Flag is set or not**

```c
uint32_t LL_LPUART_IsActiveFlag_BUSY(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_ISR.BUSY]] (`ISR` `BUSY`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
