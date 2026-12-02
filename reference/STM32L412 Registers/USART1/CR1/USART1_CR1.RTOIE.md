---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: f2cdec60d8c3
---
# USART1_CR1.RTOIE

**Receiver timeout interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[26]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_RTOIE`, `USART_CR1_RTOIE_Msk`, `USART_CR1_RTOIE_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_RTOIE;    // set
USART1->CR1 &= ~USART_CR1_RTOIE;   // clear
if (USART1->CR1 & USART_CR1_RTOIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_RTO]], [[LL_USART_EnableIT_RTO]], [[LL_USART_IsEnabledIT_RTO]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
