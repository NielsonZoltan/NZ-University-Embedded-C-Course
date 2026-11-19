---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 615ed1ddc6dd
---
# LL_LPUART_IsEnabledIT_WKUP

**Check if the LPUART Wake Up from Stop Mode Interrupt is enabled or disabled.**

```c
uint32_t LL_LPUART_IsEnabledIT_WKUP(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR3.WUFIE]] (`CR3` `WUFIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
