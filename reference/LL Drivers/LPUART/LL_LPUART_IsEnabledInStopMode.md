---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 82d6ec3c18ea
---
# LL_LPUART_IsEnabledInStopMode

**Indicate if LPUART is enabled in STOP Mode (able to wake up MCU from Stop mode or not)**

```c
uint32_t LL_LPUART_IsEnabledInStopMode(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR1.UESM]] (`CR1` `UESM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
