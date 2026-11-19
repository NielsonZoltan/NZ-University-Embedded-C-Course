---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 2916d2a70b7a
---
# LL_LPUART_SetPrescaler

**Configure Clock source prescaler for baudrate generator and oversampling**

```c
void LL_LPUART_SetPrescaler(USART_TypeDef *LPUARTx, uint32_t PrescalerValue);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `PrescalerValue`: This parameter can be one of the following values: LL_LPUART_PRESCALER_DIV1 LL_LPUART_PRESCALER_DIV2 LL_LPUART_PRESCALER_DIV4 LL_LPUART_PRESCALER_DIV6 LL_LPUART_PRESCALER_DIV8 LL_LPUART_PRESCALER_DIV10 LL_LPUART_PRESCALER_DIV12 LL_LPUART_PRESCALER_DIV16 LL_LPUART_PRESCALER_DIV32 LL_LPUART_PRESCALER_DIV64 LL_LPUART_PRESCALER_DIV128 LL_LPUART_PRESCALER_DIV256

## Returns
None

## Registers it touches
- `PRESC` `PRESCALER`

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
