---
tags: [reference, function, ll, module-usart]
status: stub
gen: f5bcdf0289a7
---
# LL_USART_SetSmartcardGuardTime

**Set Smartcard Guard time value, expressed in nb of baud clocks periods (GT[7:0] bits : Guard time value)**

```c
void LL_USART_SetSmartcardGuardTime(USART_TypeDef *USARTx, uint32_t GuardTime);
```

## Parameters
- `USARTx`: USART Instance
- `GuardTime`: Value between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_GTPR.GT]] (`GTPR` `GT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
