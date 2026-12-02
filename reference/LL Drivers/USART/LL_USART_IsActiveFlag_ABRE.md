---
tags: [reference, function, ll, module-usart]
status: stub
gen: cbe24400041a
---
# LL_USART_IsActiveFlag_ABRE

**Check if the USART Auto-Baud Rate Error Flag is set or not**

```c
uint32_t LL_USART_IsActiveFlag_ABRE(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
State of bit (1 or 0).

## Notes from ST
- Macro IS_USART_AUTOBAUDRATE_DETECTION_INSTANCE(USARTx) can be used to check whether or not Auto Baud Rate detection feature is supported by the USARTx instance.

## Registers it touches
- [[USART1_ISR.ABRE]] (`ISR` `ABRE`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
