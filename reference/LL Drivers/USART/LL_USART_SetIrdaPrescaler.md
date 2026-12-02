---
tags: [reference, function, ll, module-usart]
status: stub
gen: 48426c561fed
---
# LL_USART_SetIrdaPrescaler

**Set Irda prescaler value, used for dividing the USART clock source to achieve the Irda Low Power frequency (8 bits value)**

```c
void LL_USART_SetIrdaPrescaler(USART_TypeDef *USARTx, uint32_t PrescalerValue);
```

## Parameters
- `USARTx`: USART Instance
- `PrescalerValue`: Value between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Notes from ST
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_GTPR.PSC]] (`GTPR` `PSC`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
