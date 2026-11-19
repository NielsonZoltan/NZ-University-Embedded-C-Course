---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: fc49de629a2d
---
# LPUART1_CR1.UE

**USART enable**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_UE`, `USART_CR1_UE_Msk`, `USART_CR1_UE_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_UE;    // set
LPUART1->CR1 &= ~USART_CR1_UE;   // clear
if (LPUART1->CR1 & USART_CR1_UE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_Disable]], [[LL_LPUART_Enable]], [[LL_LPUART_IsEnabled]]

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
