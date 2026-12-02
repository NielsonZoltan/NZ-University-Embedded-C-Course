---
tags: [reference, function, ll, module-usart]
status: stub
gen: 79aa5119a477
---
# LL_USART_IsEnabledAutoBaud

**Indicate if Auto Baud-Rate Detection mechanism is enabled**

```c
uint32_t LL_USART_IsEnabledAutoBaud(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_USART_AUTOBAUDRATE_DETECTION_INSTANCE(USARTx) can be used to check whether or not Auto Baud Rate detection feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.ABREN]] (`CR2` `ABREN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
