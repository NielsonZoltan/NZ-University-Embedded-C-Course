---
tags: [reference, function, ll, module-usart]
status: stub
gen: f04f8ddc7c09
---
# LL_USART_GetBinaryDataLogic

**Retrieve Binary data configuration**

```c
uint32_t LL_USART_GetBinaryDataLogic(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[USART1_CR2]] (`CR2` `DATAINV`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
