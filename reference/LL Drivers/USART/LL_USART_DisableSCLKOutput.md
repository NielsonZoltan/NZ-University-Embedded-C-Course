---
tags: [reference, function, ll, module-usart]
status: stub
gen: 8608b2faa6f9
---
# LL_USART_DisableSCLKOutput

**Disable Clock output on SCLK pin**

```c
void LL_USART_DisableSCLKOutput(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Notes from ST
- Macro IS_USART_INSTANCE(USARTx) can be used to check whether or not Synchronous mode is supported by the USARTx instance.

## Registers it touches
- [[USART1_CR2.CLKEN]] (`CR2` `CLKEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
