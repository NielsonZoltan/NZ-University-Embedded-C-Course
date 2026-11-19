---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: aaf5d9d3f249
---
# USART1_ISR.ABRE

**ABRE**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[14]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_ABRE`, `USART_ISR_ABRE_Msk`, `USART_ISR_ABRE_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_ABRE;    // set
USART1->ISR &= ~USART_ISR_ABRE;   // clear
if (USART1->ISR & USART_ISR_ABRE) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_ABRE]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
