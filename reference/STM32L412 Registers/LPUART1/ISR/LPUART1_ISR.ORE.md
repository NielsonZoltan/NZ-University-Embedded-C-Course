---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: c3967d34697f
---
# LPUART1_ISR.ORE

**ORE**

| | |
|---|---|
| Register | [[LPUART1_ISR]] |
| Bits | `[3]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_ORE`, `USART_ISR_ORE_Msk`, `USART_ISR_ORE_Pos` |

## In C
```c
LPUART1->ISR |= USART_ISR_ORE;    // set
LPUART1->ISR &= ~USART_ISR_ORE;   // clear
if (LPUART1->ISR & USART_ISR_ORE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_ORE]]

## Related
- [[LPUART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
