---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: dc838e1cdbda
---
# USART1_CR3.WUFIE

**Wakeup from Stop mode interrupt enable**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_WUFIE`, `USART_CR3_WUFIE_Msk`, `USART_CR3_WUFIE_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_WUFIE;    // set
USART1->CR3 &= ~USART_CR3_WUFIE;   // clear
if (USART1->CR3 & USART_CR3_WUFIE) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableIT_WKUP]], [[LL_USART_EnableIT_WKUP]], [[LL_USART_IsEnabledIT_WKUP]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
