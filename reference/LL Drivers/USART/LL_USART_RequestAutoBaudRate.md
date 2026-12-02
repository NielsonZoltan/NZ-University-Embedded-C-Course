---
tags: [reference, function, ll, module-usart]
status: stub
gen: da3bb6ba9948
---
# LL_USART_RequestAutoBaudRate

**Request an Automatic Baud Rate measurement on next received data frame**

```c
void LL_USART_RequestAutoBaudRate(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_USART_AUTOBAUDRATE_DETECTION_INSTANCE(USARTx) can be used to check whether or not Auto Baud Rate detection feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_RQR.ABRRQ]] (`RQR` `ABRRQ`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
