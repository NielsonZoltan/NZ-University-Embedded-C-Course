---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 013db2363f1b
---
# LL_LPUART_EnableDEMode

**Enable Driver Enable (DE) Mode**

```c
void LL_LPUART_EnableDEMode(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.DEM]] (`CR3` `DEM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
