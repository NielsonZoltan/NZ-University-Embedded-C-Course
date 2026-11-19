---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 2fb901ffd0ab
---
# USART2_ISR.RTOF

**RTOF**

| | |
|---|---|
| Register | [[USART2_ISR]] |
| Bits | `[11]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_RTOF`, `USART_ISR_RTOF_Msk`, `USART_ISR_RTOF_Pos` |

## In C
```c
USART2->ISR |= USART_ISR_RTOF;    // set
USART2->ISR &= ~USART_ISR_RTOF;   // clear
if (USART2->ISR & USART_ISR_RTOF) { }  // test
```

## Related
- [[USART2_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
