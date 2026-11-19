---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: dfea77801731
---
# LL_LPUART_IsActiveFlag_nCTS

**Check if the LPUART CTS interrupt Flag is set or not**

```c
uint32_t LL_LPUART_IsActiveFlag_nCTS(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_ISR.CTSIF]] (`ISR` `CTSIF`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
