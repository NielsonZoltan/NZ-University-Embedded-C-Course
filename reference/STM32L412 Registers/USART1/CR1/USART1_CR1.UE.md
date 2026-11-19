---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 546f3a9b4e9c
---
# USART1_CR1.UE

**USART enable**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_UE`, `USART_CR1_UE_Msk`, `USART_CR1_UE_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_UE;    // set
USART1->CR1 &= ~USART_CR1_UE;   // clear
if (USART1->CR1 & USART_CR1_UE) { }  // test
```

## Driver functions that use it
[[LL_USART_Disable]], [[LL_USART_Enable]], [[LL_USART_IsEnabled]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
