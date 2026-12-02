---
tags: [reference, function, ll, module-usart]
status: stub
gen: 442955d3271c
---
# LL_USART_SetIrdaPowerMode

**Configure IrDA Power Mode (Normal or Low Power)**

```c
void LL_USART_SetIrdaPowerMode(USART_TypeDef *USARTx, uint32_t PowerMode);
```

## Parameters
- `USARTx`: USART Instance
- `PowerMode`: This parameter can be one of the following values: LL_USART_IRDA_POWER_NORMAL LL_USART_IRDA_POWER_LOW

## Returns
None

## Notes from ST
- Macro IS_IRDA_INSTANCE(USARTx) can be used to check whether or not IrDA feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR3.IRLP]] (`CR3` `IRLP`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
