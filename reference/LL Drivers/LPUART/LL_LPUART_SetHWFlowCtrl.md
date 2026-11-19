---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: 7a9ab044210d
---
# LL_LPUART_SetHWFlowCtrl

**Configure HW Flow Control mode (both CTS and RTS)**

```c
void LL_LPUART_SetHWFlowCtrl(USART_TypeDef *LPUARTx, uint32_t HardwareFlowControl);
```

## Parameters
- `LPUARTx`: LPUART Instance
- `HardwareFlowControl`: This parameter can be one of the following values: LL_LPUART_HWCONTROL_NONE LL_LPUART_HWCONTROL_RTS LL_LPUART_HWCONTROL_CTS LL_LPUART_HWCONTROL_RTS_CTS

## Returns
None

## Registers it touches
- [[LPUART1_CR3.CTSE]] (`CR3` `CTSE`)

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.h`
