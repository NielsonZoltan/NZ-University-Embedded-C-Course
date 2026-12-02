---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: d7f68ec9f884
---
# LPUART1_CR3.UCESM

**UCESM**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_UCESM`, `USART_CR3_UCESM_Msk`, `USART_CR3_UCESM_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_UCESM;    // set
LPUART1->CR3 &= ~USART_CR3_UCESM;   // clear
if (LPUART1->CR3 & USART_CR3_UCESM) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableClockInStopMode]], [[LL_LPUART_EnableClockInStopMode]], [[LL_LPUART_IsClockEnabledInStopMode]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
