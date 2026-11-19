---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 3da8a9447ca0
---
# USART2_ISR.TC

**TC**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[6]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `USART_ISR_TC`, `USART_ISR_TC_Msk`, `USART_ISR_TC_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_TC;    // set
USART2->ISR &= ~USART_ISR_TC;   // clear
if (USART2->ISR & USART_ISR_TC) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
