---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 479e9dcc270d
---
# LL_LPUART_TransmitData9

**Write in Transmitter Data Register (Transmit Data value, 9 bits)**

```c
void LL_LPUART_TransmitData9(USART_TypeDef *LPUARTx, uint16_t Value);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `Value`: between Min_Data=0x00 and Max_Data=0x1FF

## Returns
None

## Registers it touches
- [[LPUART1_TDR.TDR]] (`TDR` `TDR`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
