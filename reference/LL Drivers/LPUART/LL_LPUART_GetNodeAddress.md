---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 48f63efbc0ac
---
# LL_LPUART_GetNodeAddress

**Return 8 bit Address of the LPUART node as set in ADD field of CR2.**

```c
uint32_t LL_LPUART_GetNodeAddress(const USART_TypeDef *LPUARTx);
```

## Parameters
- `LPUARTx`: LPUART Instance

## Returns
Address of the LPUART node (Value between Min_Data=0 and Max_Data=255)

## Notes from ST
- If 4-bit Address Detection is selected in ADDM7, only 4bits (b3-b0) of returned value are relevant (b31-b4 are not relevant) If 7-bit Address Detection is selected in ADDM7, only 8bits (b7-b0) of returned value are relevant (b31-b8 are not relevant)

## Registers it touches
- [[LPUART1_CR2]] (`CR2` `ADD`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
