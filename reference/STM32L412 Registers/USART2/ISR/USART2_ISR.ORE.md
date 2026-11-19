---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 5f8f9c2fe286
---
# USART2_ISR.ORE

**ORE**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[3]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_ORE`, `USART_ISR_ORE_Msk`, `USART_ISR_ORE_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_ORE;    // set
USART2->ISR &= ~USART_ISR_ORE;   // clear
if (USART2->ISR & USART_ISR_ORE) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
