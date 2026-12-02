---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 0033f69675ab
---
# LL_LPUART_ReceiveData9

**Read Receiver Data register (Receive Data value, 9 bits)**

```c
uint16_t LL_LPUART_ReceiveData9(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Time Value between Min_Data=0x00 and Max_Data=0x1FF

## Registers it touches
- [[LPUART1_RDR.RDR]] (`RDR` `RDR`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
