---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 007c55c9b16c
---
# LPUART1_ISR.CTSIF

**CTSIF**

| | |
|---|---|
| Register | [[LPUART1_ISR]] |
| Bits | `[9]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_CTSIF`, `USART_ISR_CTSIF_Msk`, `USART_ISR_CTSIF_Pos` |

## In C
```c
LPUART1->ISR |= USART_ISR_CTSIF;    // set
LPUART1->ISR &= ~USART_ISR_CTSIF;   // clear
if (LPUART1->ISR & USART_ISR_CTSIF) { }  // test
```

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_nCTS]]

## Related
- [[LPUART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
