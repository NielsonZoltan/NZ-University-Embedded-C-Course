---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 43947bad6ad2
---
# USART1_ISR.PE

**PE**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_PE`, `USART_ISR_PE_Msk`, `USART_ISR_PE_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_PE;    // set
USART1->ISR &= ~USART_ISR_PE;   // clear
if (USART1->ISR & USART_ISR_PE) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_PE]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
