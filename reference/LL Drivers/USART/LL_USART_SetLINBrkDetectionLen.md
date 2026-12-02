---
tags: [reference, function, ll, module-usart]
status: stub
gen: 9528398d826c
---
# LL_USART_SetLINBrkDetectionLen

**Set LIN Break Detection Length**

```c
void LL_USART_SetLINBrkDetectionLen(USART_TypeDef *USARTx, uint32_t LINBDLength);
```

## Parameters
- `USARTx`: USART Instance
- `LINBDLength`: This parameter can be one of the following values: LL_USART_LINBREAK_DETECT_10B LL_USART_LINBREAK_DETECT_11B

## Returns
None

## Notes from ST
- Macro IS_UART_LIN_INSTANCE(USARTx) can be used to check whether or not LIN feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.LBDL]] (`CR2` `LBDL`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
