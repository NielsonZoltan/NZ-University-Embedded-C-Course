---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 9ecb5cba77c7
---
# LL_LPUART_DeInit

**De-initialize LPUART registers (Registers restored to their default values).**

```c
ErrorStatus LL_LPUART_DeInit(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: LPUART registers are de-initialized - ERROR: not applicable

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.c`
