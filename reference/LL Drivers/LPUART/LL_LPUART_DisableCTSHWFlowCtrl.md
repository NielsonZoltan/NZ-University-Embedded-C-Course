---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 6e89efce0301
---
# LL_LPUART_DisableCTSHWFlowCtrl

**Disable CTS HW Flow Control**

```c
void LL_LPUART_DisableCTSHWFlowCtrl(USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
None

## Registers it touches
- [[LPUART1_CR3.CTSE]] (`CR3` `CTSE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
