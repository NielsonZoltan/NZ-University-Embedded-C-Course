---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 5176de7ed5cc
---
# USART1_CR1.UESM

**USART enable in Stop mode**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_UESM`, `USART_CR1_UESM_Msk`, `USART_CR1_UESM_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_UESM;    // set
USART1->CR1 &= ~USART_CR1_UESM;   // clear
if (USART1->CR1 & USART_CR1_UESM) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableInStopMode]], [[LL_USART_EnableInStopMode]], [[LL_USART_IsEnabledInStopMode]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
