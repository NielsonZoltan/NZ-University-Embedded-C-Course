---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 9e21c7fb22b5
---
# LPUART1_CR3.CTSE

**CTS enable**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_CTSE`, `USART_CR3_CTSE_Msk`, `USART_CR3_CTSE_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_CTSE;    // set
LPUART1->CR3 &= ~USART_CR3_CTSE;   // clear
if (LPUART1->CR3 & USART_CR3_CTSE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableCTSHWFlowCtrl]], [[LL_LPUART_EnableCTSHWFlowCtrl]], [[LL_LPUART_GetHWFlowCtrl]], [[LL_LPUART_SetHWFlowCtrl]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
