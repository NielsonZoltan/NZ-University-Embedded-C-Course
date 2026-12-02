---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 2c3b4dbc2bbd
---
# USART1_ISR.ORE

**ORE**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[3]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_ORE`, `USART_ISR_ORE_Msk`, `USART_ISR_ORE_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_ORE;    // set
USART1->ISR &= ~USART_ISR_ORE;   // clear
if (USART1->ISR & USART_ISR_ORE) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_ORE]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
