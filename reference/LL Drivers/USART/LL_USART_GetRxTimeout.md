---
tags: [reference, function, ll, module-usart]
status: stub
gen: ae32410a59f8
---
# LL_USART_GetRxTimeout

**Get Receiver Time Out Value (expressed in nb of bits duration)**

```c
uint32_t LL_USART_GetRxTimeout(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0x00FFFFFF

## Registers it touches
- [[USART1_RTOR.RTO]] (`RTOR` `RTO`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
