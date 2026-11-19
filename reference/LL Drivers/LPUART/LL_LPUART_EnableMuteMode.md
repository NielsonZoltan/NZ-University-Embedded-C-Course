---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 0fa6ea21e7f5
---
# LL_LPUART_EnableMuteMode

**Allow switch between Mute Mode and Active mode**

```c
void LL_LPUART_EnableMuteMode(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR1.MME]] (`CR1` `MME`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
