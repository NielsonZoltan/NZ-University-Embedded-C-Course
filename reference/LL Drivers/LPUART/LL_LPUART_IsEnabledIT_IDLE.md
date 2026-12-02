---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 416986089c8b
---
# LL_LPUART_IsEnabledIT_IDLE

**Check if the LPUART IDLE Interrupt source is enabled or disabled.**

```c
uint32_t LL_LPUART_IsEnabledIT_IDLE(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR1.IDLEIE]] (`CR1` `IDLEIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
