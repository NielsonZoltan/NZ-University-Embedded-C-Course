---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d658513ea5ff
---
# LPUART1_CR1.M1

**Word length**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[28]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_M1`, `USART_CR1_M1_Msk`, `USART_CR1_M1_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_M1;    // set
LPUART1->CR1 &= ~USART_CR1_M1;   // clear
if (LPUART1->CR1 & USART_CR1_M1) { }  // test
```

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
