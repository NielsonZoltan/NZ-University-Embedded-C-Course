---
tags: [reference, function, ll, module-usart]
status: stub
gen: e3cbe3c08c5e
---
# LL_USART_DisableDMADeactOnRxErr

**Disable DMA Disabling on Reception Error**

```c
void LL_USART_DisableDMADeactOnRxErr(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_CR3.DDRE]] (`CR3` `DDRE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
