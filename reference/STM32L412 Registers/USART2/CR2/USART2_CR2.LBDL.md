---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: ef21b771862b
---
# USART2_CR2.LBDL

**LIN break detection length**

| | |
|---|---|
| Register | [[USART2_CR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_LBDL`, `USART_CR2_LBDL_Msk`, `USART_CR2_LBDL_Pos` |

## In C
```c
USART2->CR2 |= USART_CR2_LBDL;    // set
USART2->CR2 &= ~USART_CR2_LBDL;   // clear
if (USART2->CR2 & USART_CR2_LBDL) { }  // test
```

## Related
- [[USART2_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
