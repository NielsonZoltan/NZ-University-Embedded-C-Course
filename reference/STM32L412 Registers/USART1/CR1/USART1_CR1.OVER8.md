---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 241f28d94c7e
---
# USART1_CR1.OVER8

**Oversampling mode**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_OVER8`, `USART_CR1_OVER8_Msk`, `USART_CR1_OVER8_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_OVER8;    // set
USART1->CR1 &= ~USART_CR1_OVER8;   // clear
if (USART1->CR1 & USART_CR1_OVER8) { }  // test
```

## Driver functions that use it
[[LL_USART_GetOverSampling]], [[LL_USART_SetOverSampling]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
