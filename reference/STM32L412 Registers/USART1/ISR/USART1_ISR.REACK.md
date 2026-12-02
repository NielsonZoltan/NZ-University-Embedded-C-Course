---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 062abe6d6ae9
---
# USART1_ISR.REACK

**REACK**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[22]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_REACK`, `USART_ISR_REACK_Msk`, `USART_ISR_REACK_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_REACK;    // set
USART1->ISR &= ~USART_ISR_REACK;   // clear
if (USART1->ISR & USART_ISR_REACK) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_REACK]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
