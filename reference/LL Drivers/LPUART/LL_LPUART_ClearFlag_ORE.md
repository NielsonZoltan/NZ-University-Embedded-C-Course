---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: d228a86c89cd
---
# LL_LPUART_ClearFlag_ORE

**Clear OverRun Error Flag**

```c
void LL_LPUART_ClearFlag_ORE(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_ICR.ORECF]] (`ICR` `ORECF`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
