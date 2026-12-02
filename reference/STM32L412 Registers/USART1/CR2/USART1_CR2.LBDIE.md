---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 61cbea80233e
---
# USART1_CR2.LBDIE

**LIN break detection interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR2]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR2_LBDIE`, `USART_CR2_LBDIE_Msk`, `USART_CR2_LBDIE_Pos` |

## In C
```c
USART1->CR2 |= USART_CR2_LBDIE;    // set
USART1->CR2 &= ~USART_CR2_LBDIE;   // clear
if (USART1->CR2 & USART_CR2_LBDIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_LBD]], [[LL_USART_EnableIT_LBD]], [[LL_USART_IsEnabledIT_LBD]]

## Related
- [[USART1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
