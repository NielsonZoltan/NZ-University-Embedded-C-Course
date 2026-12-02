---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 31bc9ff437af
---
# USART1_CR1.MME

**Mute mode enable**

| | |
|---|---|
| Register | [[USART1_CR1]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR1_MME`, `USART_CR1_MME_Msk`, `USART_CR1_MME_Pos` |

## In C
```c
USART1->CR1 |= USART_CR1_MME;    // set
USART1->CR1 &= ~USART_CR1_MME;   // clear
if (USART1->CR1 & USART_CR1_MME) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableMuteMode]], [[LL_USART_EnableMuteMode]], [[LL_USART_IsEnabledMuteMode]]

## Related
- [[USART1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
