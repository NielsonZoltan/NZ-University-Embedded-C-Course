---
tags: [reference, function, ll, module-usart]
status: stub
gen: 7c1609fa9ce0
---
# LL_USART_SetOverSampling

**Set Oversampling to 8-bit or 16-bit mode**

```c
void LL_USART_SetOverSampling(USART_TypeDef *USARTx, uint32_t OverSampling);
```

## Parameters
- `USARTx`: USART Instance
- `OverSampling`: This parameter can be one of the following values: LL_USART_OVERSAMPLING_16 LL_USART_OVERSAMPLING_8

## Returns
None

## Registers it touches
- [[USART1_CR1.OVER8]] (`CR1` `OVER8`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
