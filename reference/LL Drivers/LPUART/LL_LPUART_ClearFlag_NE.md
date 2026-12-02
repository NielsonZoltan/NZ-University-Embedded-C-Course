---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: e48e9d5e43ff
---
# LL_LPUART_ClearFlag_NE

**Clear Noise detected Flag**

```c
void LL_LPUART_ClearFlag_NE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_ICR]] (`ICR` `NECF`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
