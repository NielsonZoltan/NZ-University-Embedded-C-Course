---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: e351807c8902
---
# LPUART1_CR3.RTSE

**RTS enable**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_RTSE`, `USART_CR3_RTSE_Msk`, `USART_CR3_RTSE_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_RTSE;    // set
LPUART1->CR3 &= ~USART_CR3_RTSE;   // clear
if (LPUART1->CR3 & USART_CR3_RTSE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableRTSHWFlowCtrl]], [[LL_LPUART_EnableRTSHWFlowCtrl]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
