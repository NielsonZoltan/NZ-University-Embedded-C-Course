---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 61f73a8c2dd5
---
# USART1_CR3.EIE

**Error interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_EIE`, `USART_CR3_EIE_Msk`, `USART_CR3_EIE_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_EIE;    // set
USART1->CR3 &= ~USART_CR3_EIE;   // clear
if (USART1->CR3 & USART_CR3_EIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_ERROR]], [[LL_USART_EnableIT_ERROR]], [[LL_USART_IsEnabledIT_ERROR]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
