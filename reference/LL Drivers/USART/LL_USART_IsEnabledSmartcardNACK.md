---
tags: [reference, function, ll, module-usart]
status: stub
gen: 7f15d1630c36
---
# LL_USART_IsEnabledSmartcardNACK

**Indicate if Smartcard NACK transmission is enabled**

```c
uint32_t LL_USART_IsEnabledSmartcardNACK(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.NACK]] (`CR3` `NACK`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
