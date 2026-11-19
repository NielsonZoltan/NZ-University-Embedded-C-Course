---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 69fa8e7f2cbb
---
# LL_LPUART_GetWakeUpMethod

**Return Receiver Wake Up method from Mute mode**

```c
uint32_t LL_LPUART_GetWakeUpMethod(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPUART1_CR1.WAKE]] (`CR1` `WAKE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
