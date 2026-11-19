---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: c041cdd29676
---
# LPUART1_CR1.IDLEIE

**IDLE interrupt enable**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_IDLEIE`, `USART_CR1_IDLEIE_Msk`, `USART_CR1_IDLEIE_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_IDLEIE;    // set
LPUART1->CR1 &= ~USART_CR1_IDLEIE;   // clear
if (LPUART1->CR1 & USART_CR1_IDLEIE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableIT_IDLE]], [[LL_LPUART_EnableIT_IDLE]], [[LL_LPUART_IsEnabledIT_IDLE]]

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
