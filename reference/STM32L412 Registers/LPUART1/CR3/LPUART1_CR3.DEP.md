---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 1740497df53b
---
# LPUART1_CR3.DEP

**Driver enable polarity selection**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_DEP`, `USART_CR3_DEP_Msk`, `USART_CR3_DEP_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_DEP;    // set
LPUART1->CR3 &= ~USART_CR3_DEP;   // clear
if (LPUART1->CR3 & USART_CR3_DEP) { }  // test
```

## Driver functions that use it
[[LL_LPUART_GetDESignalPolarity]], [[LL_LPUART_SetDESignalPolarity]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
