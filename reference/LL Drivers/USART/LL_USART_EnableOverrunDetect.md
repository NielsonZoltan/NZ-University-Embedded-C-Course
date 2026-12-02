---
tags: [reference, function, ll, module-usart]
status: stub
gen: cd8320c814f4
---
# LL_USART_EnableOverrunDetect

**Enable Overrun detection**

```c
void LL_USART_EnableOverrunDetect(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR3.OVRDIS]] (`CR3` `OVRDIS`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
