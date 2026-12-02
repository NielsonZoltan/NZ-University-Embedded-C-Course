---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 52e32451a540
---
# USART1_CR2.CLKEN

**Clock enable**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_CLKEN`, `USART_CR2_CLKEN_Msk`, `USART_CR2_CLKEN_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_CLKEN;    // set
USART1->CR2 &= ~USART_CR2_CLKEN;   // clear
if (USART1->CR2 & USART_CR2_CLKEN) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableSCLKOutput]], [[LL_USART_EnableSCLKOutput]], [[LL_USART_IsEnabledSCLKOutput]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
