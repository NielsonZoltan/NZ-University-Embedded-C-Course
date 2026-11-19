---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 0773f105bc27
---
# LPUART1_ISR.CMF

**CMF**

| | |
|---|---|
| Register | [[LPUART1_ISR]] |
| Bits | `[17]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_CMF`, `USART_ISR_CMF_Msk`, `USART_ISR_CMF_Pos` |

## In C
```c
LPUART1->ISR |= USART_ISR_CMF;    // set
LPUART1->ISR &= ~USART_ISR_CMF;   // clear
if (LPUART1->ISR & USART_ISR_CMF) { }  // test
```

## Driver functions that use it
[[LL_LPUART_IsActiveFlag_CM]]

## Related
- [[LPUART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
