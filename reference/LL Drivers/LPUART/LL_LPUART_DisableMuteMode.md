---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 38319ef8829a
---
# LL_LPUART_DisableMuteMode

**Prevent Mute Mode use. Set Receiver in active mode permanently.**

```c
void LL_LPUART_DisableMuteMode(USART_TypeDef *LPUARTx);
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
