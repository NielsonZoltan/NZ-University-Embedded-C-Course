---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: a0935fece6cf
---
# USART1_CR3.TCBGTIE

**Transmission complete before guard time interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_TCBGTIE`, `USART_CR3_TCBGTIE_Msk`, `USART_CR3_TCBGTIE_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_TCBGTIE;    // set
USART1->CR3 &= ~USART_CR3_TCBGTIE;   // clear
if (USART1->CR3 & USART_CR3_TCBGTIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_TCBGT]], [[LL_USART_EnableIT_TCBGT]], [[LL_USART_IsEnabledIT_TCBGT]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
