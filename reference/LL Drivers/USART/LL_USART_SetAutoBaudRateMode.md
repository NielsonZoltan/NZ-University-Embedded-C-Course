---
tags: [reference, function, ll, module-usart]
status: stub
gen: 7505ca4e953e
---
# LL_USART_SetAutoBaudRateMode

**Set Auto Baud-Rate mode bits**

```c
void LL_USART_SetAutoBaudRateMode(USART_TypeDef *USARTx, uint32_t AutoBaudRateMode);
```

## Parameters
- `USARTx`: USART Instance
- `AutoBaudRateMode`: This parameter can be one of the following values: LL_USART_AUTOBAUD_DETECT_ON_STARTBIT LL_USART_AUTOBAUD_DETECT_ON_FALLINGEDGE LL_USART_AUTOBAUD_DETECT_ON_7F_FRAME LL_USART_AUTOBAUD_DETECT_ON_55_FRAME

## Returns
None

## Notes from ST
- Macro IS_USART_AUTOBAUDRATE_DETECTION_INSTANCE(USARTx) can be used to check whether or not Auto Baud Rate detection feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2]] (`CR2` `ABRMODE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
