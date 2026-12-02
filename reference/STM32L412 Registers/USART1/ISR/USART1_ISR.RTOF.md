---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 1e240c7b77ef
---
# USART1_ISR.RTOF

**RTOF**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[11]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_RTOF`, `USART_ISR_RTOF_Msk`, `USART_ISR_RTOF_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_RTOF;    // set
USART1->ISR &= ~USART_ISR_RTOF;   // clear
if (USART1->ISR & USART_ISR_RTOF) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_RTO]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
