---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 50507e259158
---
# LL_LPUART_EnableInStopMode

**LPUART enabled in STOP Mode**

```c
void LL_LPUART_EnableInStopMode(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Notes from ST
- When this function is enabled, LPUART is able to wake up the MCU from Stop mode, provided that LPUART clock selection is HSI or LSE in RCC.

## Registers it touches
- [[LPUART1_CR1.UESM]] (`CR1` `UESM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
