---
tags: [reference, function, ll, module-usart]
status: stub
gen: 395e1342da10
---
# LL_USART_SetWakeUpMethod

**Set Receiver Wake Up method from Mute mode.**

```c
void LL_USART_SetWakeUpMethod(USART_TypeDef *USARTx, uint32_t Method);
```

## Parameters
- `USARTx`: USART Instance
- `Method`: This parameter can be one of the following values: LL_USART_WAKEUP_IDLELINE LL_USART_WAKEUP_ADDRESSMARK

## Returns
None

## Registers it touches
- [[USART1_CR1.WAKE]] (`CR1` `WAKE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
