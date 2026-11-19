---
tags: [reference, function, ll, module-usart]
status: stub
gen: c874f8b24041
---
# LL_USART_SetSmartcardPrescaler

**Set Smartcard prescaler value, used for dividing the USART clock source to provide the SMARTCARD Clock (5 bits value)**

```c
void LL_USART_SetSmartcardPrescaler(USART_TypeDef *USARTx, uint32_t PrescalerValue);
```

## Parameters
- `USARTx`: USART Instance
- `PrescalerValue`: Value between Min_Data=0 and Max_Data=31

## Returns
None

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_GTPR.PSC]] (`GTPR` `PSC`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
