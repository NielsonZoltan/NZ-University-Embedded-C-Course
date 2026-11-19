---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: a9d6e8a298c3
---
# USART1_CR2.CPHA

**Clock phase**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_CPHA`, `USART_CR2_CPHA_Msk`, `USART_CR2_CPHA_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_CPHA;    // set
USART1->CR2 &= ~USART_CR2_CPHA;   // clear
if (USART1->CR2 & USART_CR2_CPHA) { }  // test
```

## Driver functions that use it
[[LL_USART_GetClockPhase]], [[LL_USART_SetClockPhase]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
