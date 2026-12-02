---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: f14ff579c54d
---
# LPUART1_ISR.TC

**TC**

| | |
|---|---|
| Register | [[LPUART1_ISR]] |
| Bits | `[6]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `USART_ISR_TC`, `USART_ISR_TC_Msk`, `USART_ISR_TC_Pos` |

## In C
```c
LPUART1->ISR |= USART_ISR_TC;    // set
LPUART1->ISR &= ~USART_ISR_TC;   // clear
if (LPUART1->ISR & USART_ISR_TC) { }  // test
```

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_TC]]

## Related
- [[LPUART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
