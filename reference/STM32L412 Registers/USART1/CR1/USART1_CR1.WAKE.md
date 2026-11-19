---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 202fff9c0fcd
---
# USART1_CR1.WAKE

**Receiver wakeup method**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_WAKE`, `USART_CR1_WAKE_Msk`, `USART_CR1_WAKE_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_WAKE;    // set
USART1->CR1 &= ~USART_CR1_WAKE;   // clear
if (USART1->CR1 & USART_CR1_WAKE) { }  // test
```

## Driver functions that use it
[[LL_USART_GetWakeUpMethod]], [[LL_USART_SetWakeUpMethod]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
