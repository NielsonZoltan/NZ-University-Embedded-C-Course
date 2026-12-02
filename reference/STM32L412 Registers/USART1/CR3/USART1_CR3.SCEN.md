---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: aec8bf0cb4bd
---
# USART1_CR3.SCEN

**Smartcard mode enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_SCEN`, `USART_CR3_SCEN_Msk`, `USART_CR3_SCEN_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_SCEN;    // set
USART1->CR3 &= ~USART_CR3_SCEN;   // clear
if (USART1->CR3 & USART_CR3_SCEN) { }  // test
```

## Driver functions that use it
[[LL_USART_ConfigSmartcardMode]], [[LL_USART_DisableSmartcard]], [[LL_USART_EnableSmartcard]], [[LL_USART_IsEnabledSmartcard]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
