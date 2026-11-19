---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 74926c035e84
---
# USART2_CR3.ONEBIT

**One sample bit method enable**

| | |
|---|---|
| Register | [[USART2_CR3]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_ONEBIT`, `USART_CR3_ONEBIT_Msk`, `USART_CR3_ONEBIT_Pos` |

## In C
```c
USART2->CR3 |= USART_CR3_ONEBIT;    // set
USART2->CR3 &= ~USART_CR3_ONEBIT;   // clear
if (USART2->CR3 & USART_CR3_ONEBIT) { }  // test
```

## Related
- [[USART2_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
