---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 34e6315fd453
---
# USART1_ISR.SBKF

**SBKF**

| | |
|---|---|
| Register | [[USART1_ISR]] |
| Bits | `[18]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_ISR_SBKF`, `USART_ISR_SBKF_Msk`, `USART_ISR_SBKF_Pos` |

## In C
```c
USART1->ISR |= USART_ISR_SBKF;    // set
USART1->ISR &= ~USART_ISR_SBKF;   // clear
if (USART1->ISR & USART_ISR_SBKF) { }  // test
```

## Driver functions that use it
[[LL_USART_IsActiveFlag_SBK]]

## Related
- [[USART1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
