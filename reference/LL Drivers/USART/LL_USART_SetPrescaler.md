---
tags: [reference, function, ll, module-usart]
status: stub
gen: 4ca7638bfb7b
---
# LL_USART_SetPrescaler

**Configure Clock source prescaler for baudrate generator and oversampling**

```c
void LL_USART_SetPrescaler(USART_TypeDef *USARTx, uint32_t PrescalerValue);
```

## Parameters
- `USARTx`: USART Instance
- `PrescalerValue`: This parameter can be one of the following values: LL_USART_PRESCALER_DIV1 LL_USART_PRESCALER_DIV2 LL_USART_PRESCALER_DIV4 LL_USART_PRESCALER_DIV6 LL_USART_PRESCALER_DIV8 LL_USART_PRESCALER_DIV10 LL_USART_PRESCALER_DIV12 LL_USART_PRESCALER_DIV16 LL_USART_PRESCALER_DIV32 LL_USART_PRESCALER_DIV64 LL_USART_PRESCALER_DIV128 LL_USART_PRESCALER_DIV256

## Returns
None

## Notes from ST
- Macro IS_UART_FIFO_INSTANCE(USARTx) can be used to check whether or not FIFO mode feature is supported by the USARTx instance.

## Registers it touches
- `PRESC` `PRESCALER`

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
