---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 55fb4bd5a2f9
---
# LL_LPUART_DisableOverrunDetect

**Disable Overrun detection**

```c
void LL_LPUART_DisableOverrunDetect(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.OVRDIS]] (`CR3` `OVRDIS`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
