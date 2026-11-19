---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 1f1c5223a097
---
# LL_LPUART_IsEnabledMuteMode

**Indicate if switch between Mute Mode and Active mode is allowed**

```c
uint32_t LL_LPUART_IsEnabledMuteMode(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR1.MME]] (`CR1` `MME`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
