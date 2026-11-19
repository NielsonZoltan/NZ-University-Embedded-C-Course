---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 730c068a908b
---
# LL_LPUART_DisableInStopMode

**LPUART disabled in STOP Mode**

```c
void LL_LPUART_DisableInStopMode(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Notes from ST
- When this function is disabled, LPUART is not able to wake up the MCU from Stop mode

## Registers it touches
- [[LPUART1_CR1.UESM]] (`CR1` `UESM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
