---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 7e6951e4b47f
---
# USART2_ISR.CMF

**CMF**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[17]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_CMF`, `USART_ISR_CMF_Msk`, `USART_ISR_CMF_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_CMF;    // set
USART2->ISR &= ~USART_ISR_CMF;   // clear
if (USART2->ISR & USART_ISR_CMF) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
