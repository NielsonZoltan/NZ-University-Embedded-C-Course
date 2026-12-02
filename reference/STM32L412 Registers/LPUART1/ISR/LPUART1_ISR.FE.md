---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: ad5ddf4dc6c9
---
# LPUART1_ISR.FE

**FE**

| | |
|---|---|
| Register | [[LPUART1_ISR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_FE`, `USART_ISR_FE_Msk`, `USART_ISR_FE_Pos` |

## In C
```c
LPUART1->ISR |= USART_ISR_FE;    // set
LPUART1->ISR &= ~USART_ISR_FE;   // clear
if (LPUART1->ISR & USART_ISR_FE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_FE]]

## Related
- [[LPUART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
