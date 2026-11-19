---
tags: [reference, function, ll, module-usart]
status: stub
gen: c6895a4ba9b4
---
# LL_USART_RequestBreakSending

**Request Break sending**

```c
void LL_USART_RequestBreakSending(USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
None

## Registers it touches
- [[USART1_RQR.SBKRQ]] (`RQR` `SBKRQ`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
