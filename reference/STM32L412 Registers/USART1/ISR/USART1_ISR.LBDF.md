---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: a726490fc711
---
# USART1_ISR.LBDF

**LBDF**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[8]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_LBDF`, `USART_ISR_LBDF_Msk`, `USART_ISR_LBDF_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_LBDF;    // set
USART1->ISR &= ~USART_ISR_LBDF;   // clear
if (USART1->ISR & USART_ISR_LBDF) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_LBD]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
