---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 1a5e6ed1c5f1
---
# USART1_CR1.IDLEIE

**IDLE interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_IDLEIE`, `USART_CR1_IDLEIE_Msk`, `USART_CR1_IDLEIE_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_IDLEIE;    // set
USART1->CR1 &= ~USART_CR1_IDLEIE;   // clear
if (USART1->CR1 & USART_CR1_IDLEIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_IDLE]], [[LL_USART_EnableIT_IDLE]], [[LL_USART_IsEnabledIT_IDLE]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
