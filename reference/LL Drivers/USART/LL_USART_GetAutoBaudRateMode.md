---
tags: [reference, function, ll, module-usart]
status: stub
gen: 9c2886aea93e
---
# LL_USART_GetAutoBaudRateMode

**Return Auto Baud-Rate mode**

```c
uint32_t LL_USART_GetAutoBaudRateMode(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- Macro IS_USART_AUTOBAUDRATE_DETECTION_INSTANCE(USARTx) can be used to check whether or not Auto Baud Rate detection feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2]] (`CR2` `ABRMODE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
