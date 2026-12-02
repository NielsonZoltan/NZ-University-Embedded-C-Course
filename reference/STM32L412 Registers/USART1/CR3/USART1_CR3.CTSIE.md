---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d955d557c04b
---
# USART1_CR3.CTSIE

**CTS interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_CTSIE`, `USART_CR3_CTSIE_Msk`, `USART_CR3_CTSIE_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_CTSIE;    // set
USART1->CR3 &= ~USART_CR3_CTSIE;   // clear
if (USART1->CR3 & USART_CR3_CTSIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_CTS]], [[LL_USART_EnableIT_CTS]], [[LL_USART_IsEnabledIT_CTS]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
