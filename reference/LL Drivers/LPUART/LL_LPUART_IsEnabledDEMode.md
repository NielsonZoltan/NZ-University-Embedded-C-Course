---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 4c930248be16
---
# LL_LPUART_IsEnabledDEMode

**Indicate if Driver Enable (DE) Mode is enabled**

```c
uint32_t LL_LPUART_IsEnabledDEMode(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPUART1_CR3.DEM]] (`CR3` `DEM`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
