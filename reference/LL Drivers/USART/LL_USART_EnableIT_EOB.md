---
tags: [reference, function, ll, module-usart]
status: stub
gen: 31d8fd21add9
---
# LL_USART_EnableIT_EOB

**Enable End Of Block Interrupt**

```c
void LL_USART_EnableIT_EOB(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1.EOBIE]] (`CR1` `EOBIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
