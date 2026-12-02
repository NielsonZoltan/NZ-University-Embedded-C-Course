---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 6b6bad96cfa6
---
# USART1_CR1.CMIE

**Character match interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_CMIE`, `USART_CR1_CMIE_Msk`, `USART_CR1_CMIE_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_CMIE;    // set
USART1->CR1 &= ~USART_CR1_CMIE;   // clear
if (USART1->CR1 & USART_CR1_CMIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_CM]], [[LL_USART_EnableIT_CM]], [[LL_USART_IsEnabledIT_CM]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
