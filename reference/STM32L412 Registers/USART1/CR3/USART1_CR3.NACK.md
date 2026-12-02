---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: a66e32bab477
---
# USART1_CR3.NACK

**Smartcard NACK enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_NACK`, `USART_CR3_NACK_Msk`, `USART_CR3_NACK_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_NACK;    // set
USART1->CR3 &= ~USART_CR3_NACK;   // clear
if (USART1->CR3 & USART_CR3_NACK) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableSmartcardNACK]], [[LL_USART_EnableSmartcardNACK]], [[LL_USART_IsEnabledSmartcardNACK]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
