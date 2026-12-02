---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: e70c085fac2c
---
# LL_LPUART_GetBinaryDataLogic

**Retrieve Binary data configuration**

```c
uint32_t LL_LPUART_GetBinaryDataLogic(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR2]] (`CR2` `DATAINV`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
