---
tags: [reference, function, ll, module-usart]
status: stub
gen: 490fd22a174d
---
# LL_USART_IsEnabledIT_ERROR

**Check if the USART Error Interrupt is enabled or disabled.**

```c
uint32_t LL_USART_IsEnabledIT_ERROR(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[USART1_CR3.EIE]] (`CR3` `EIE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
