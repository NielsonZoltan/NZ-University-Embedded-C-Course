---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 734642181be2
---
# LL_LPUART_GetPrescaler

**Retrieve the Clock source prescaler for baudrate generator and oversampling**

```c
uint32_t LL_LPUART_GetPrescaler(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `PRESC` `PRESCALER`

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
