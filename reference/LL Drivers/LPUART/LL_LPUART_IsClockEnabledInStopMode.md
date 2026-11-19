---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 373ff27193ba
---
# LL_LPUART_IsClockEnabledInStopMode

**Indicate if LPUART clock is enabled in STOP Mode**

```c
uint32_t LL_LPUART_IsClockEnabledInStopMode(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR3.UCESM]] (`CR3` `UCESM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
