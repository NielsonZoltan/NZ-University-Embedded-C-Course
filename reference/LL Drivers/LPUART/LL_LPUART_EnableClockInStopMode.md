---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: b5eae6b2e4ac
---
# LL_LPUART_EnableClockInStopMode

**LPUART Clock enabled in STOP Mode**

```c
void LL_LPUART_EnableClockInStopMode(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Notes from ST
- When this function is called, LPUART Clock is enabled while in STOP mode

## Registers it touches
- [[LPUART1_CR3.UCESM]] (`CR3` `UCESM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
