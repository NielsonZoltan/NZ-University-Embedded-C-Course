---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: bf79ce004dca
---
# LPUART1_CR1.MME

**Mute mode enable**

| | |
|---|---|
| Register | [[LPUART1_CR1]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_MME`, `USART_CR1_MME_Msk`, `USART_CR1_MME_Pos` |

## In C
```c
LPUART1->CR1 |= USART_CR1_MME;    // set
LPUART1->CR1 &= ~USART_CR1_MME;   // clear
if (LPUART1->CR1 & USART_CR1_MME) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableMuteMode]], [[LL_LPUART_EnableMuteMode]], [[LL_LPUART_IsEnabledMuteMode]]

## Related
- [[LPUART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
