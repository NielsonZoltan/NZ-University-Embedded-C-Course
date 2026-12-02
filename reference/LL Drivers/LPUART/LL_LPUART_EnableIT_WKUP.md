---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 893901d25f76
---
# LL_LPUART_EnableIT_WKUP

**Enable Wake Up from Stop Mode Interrupt**

```c
void LL_LPUART_EnableIT_WKUP(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.WUFIE]] (`CR3` `WUFIE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
