---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 3beebf064ad0
---
# LPUART1_CR3.WUFIE

**Wakeup from Stop mode interrupt enable**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[22]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_WUFIE`, `USART_CR3_WUFIE_Msk`, `USART_CR3_WUFIE_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_WUFIE;    // set
LPUART1->CR3 &= ~USART_CR3_WUFIE;   // clear
if (LPUART1->CR3 & USART_CR3_WUFIE) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableIT_WKUP]], [[LL_LPUART_EnableIT_WKUP]], [[LL_LPUART_IsEnabledIT_WKUP]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
