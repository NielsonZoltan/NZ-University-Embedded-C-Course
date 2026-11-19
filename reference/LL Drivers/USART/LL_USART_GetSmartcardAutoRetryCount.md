---
tags: [reference, function, ll, module-usart]
status: stub
gen: 48dd645ba04c
---
# LL_USART_GetSmartcardAutoRetryCount

**Return Smartcard Auto-Retry Count value (SCARCNT[2:0] bits)**

```c
uint32_t LL_USART_GetSmartcardAutoRetryCount(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Smartcard Auto-Retry Count value (Value between Min_Data=0 and Max_Data=7)

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.SCARCNT]] (`CR3` `SCARCNT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
