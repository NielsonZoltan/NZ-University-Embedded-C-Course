---
tags: [reference, function, ll, module-usart]
status: stub
gen: 847fea20d64c
---
# LL_USART_GetIrdaPrescaler

**Return Irda prescaler value, used for dividing the USART clock source to achieve the Irda Low Power frequency (8 bits value)**

```c
uint32_t LL_USART_GetIrdaPrescaler(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Irda prescaler value (Value between Min_Data=0x00 and Max_Data=0xFF)

## Notes from ST
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_GTPR.PSC]] (`GTPR` `PSC`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
