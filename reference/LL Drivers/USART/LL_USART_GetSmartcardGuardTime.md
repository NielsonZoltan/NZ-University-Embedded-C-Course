---
tags: [reference, function, ll, module-usart]
status: stub
gen: 53d6dfd9483a
---
# LL_USART_GetSmartcardGuardTime

**Return Smartcard Guard time value, expressed in nb of baud clocks periods (GT[7:0] bits : Guard time value)**

```c
uint32_t LL_USART_GetSmartcardGuardTime(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Smartcard Guard time value (Value between Min_Data=0x00 and Max_Data=0xFF)

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_GTPR.GT]] (`GTPR` `GT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
