---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 3ae7aca2a433
---
# USART1_ISR.TEACK

**TEACK**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[21]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_TEACK`, `USART_ISR_TEACK_Msk`, `USART_ISR_TEACK_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_TEACK;    // set
USART1->ISR &= ~USART_ISR_TEACK;   // clear
if (USART1->ISR & USART_ISR_TEACK) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_TEACK]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
