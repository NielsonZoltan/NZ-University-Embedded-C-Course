---
tags: [reference, function, ll, module-usart]
status: stub
gen: 397b80cb6f04
---
# LL_USART_TransmitData9

**Write in Transmitter Data Register (Transmit Data value, 9 bits)**

```c
void LL_USART_TransmitData9(USART_TypeDef *USARTx, uint16_t Value);
```

## Parameters
- `USARTx`: USART Instance
- `Value`: between Min_Data=0x00 and Max_Data=0x1FF

## Returns
None

## Registers it touches
- [[USART1_TDR.TDR]] (`TDR` `TDR`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
