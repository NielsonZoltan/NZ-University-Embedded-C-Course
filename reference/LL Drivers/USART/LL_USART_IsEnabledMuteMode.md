---
tags: [reference, function, ll, module-usart]
status: stub
gen: 89a048a6ceda
---
# LL_USART_IsEnabledMuteMode

**Indicate if switch between Mute Mode and Active mode is allowed**

```c
uint32_t LL_USART_IsEnabledMuteMode(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR1.MME]] (`CR1` `MME`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
