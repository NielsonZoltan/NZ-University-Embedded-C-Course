---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: b9df5bf88b0a
---
# USART1_ISR.CTS

**CTS**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[10]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_CTS`, `USART_ISR_CTS_Msk`, `USART_ISR_CTS_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_CTS;    // set
USART1->ISR &= ~USART_ISR_CTS;   // clear
if (USART1->ISR & USART_ISR_CTS) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_CTS]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
