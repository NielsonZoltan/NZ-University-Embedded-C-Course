---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: ba4f24a8a2ae
---
# USART1_CR1.M1

**Word length**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[28]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_M1`, `USART_CR1_M1_Msk`, `USART_CR1_M1_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_M1;    // set
USART1->CR1 &= ~USART_CR1_M1;   // clear
if (USART1->CR1 & USART_CR1_M1) { }  // test
```

## Driver functions that use it
[[LL_USART_GetDataWidth]], [[LL_USART_SetDataWidth]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
