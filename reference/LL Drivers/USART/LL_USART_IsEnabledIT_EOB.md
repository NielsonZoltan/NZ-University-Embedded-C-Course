---
tags: [reference, function, ll, module-usart]
status: stub
gen: b93c8ce4b37f
---
# LL_USART_IsEnabledIT_EOB

**Check if the USART End Of Block Interrupt is enabled or disabled.**

```c
uint32_t LL_USART_IsEnabledIT_EOB(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR1.EOBIE]] (`CR1` `EOBIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
