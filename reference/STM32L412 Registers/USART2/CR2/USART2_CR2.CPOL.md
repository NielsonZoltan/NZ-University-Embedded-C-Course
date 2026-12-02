---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d32f2833138e
---
# USART2_CR2.CPOL

**Clock polarity**

| | |
|---|---|
| Register | [[USART2_CR2]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_CPOL`, `USART_CR2_CPOL_Msk`, `USART_CR2_CPOL_Pos` |

## In C
```c
USART2->CR2 |= USART_CR2_CPOL;    // set
USART2->CR2 &= ~USART_CR2_CPOL;   // clear
if (USART2->CR2 & USART_CR2_CPOL) { }  // test
```

## Related
- [[USART2_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
