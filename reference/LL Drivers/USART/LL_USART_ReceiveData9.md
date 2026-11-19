---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0f51532b67c6
---
# LL_USART_ReceiveData9

**Read Receiver Data register (Receive Data value, 9 bits)**

```c
uint16_t LL_USART_ReceiveData9(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0x1FF

## Registers it touches
- [[USART1_RDR.RDR]] (`RDR` `RDR`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
