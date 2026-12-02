---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: b9a91f3fa621
---
# USART1_CR3.UCESM

**USART Clock Enable in Stop mode**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_UCESM`, `USART_CR3_UCESM_Msk`, `USART_CR3_UCESM_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_UCESM;    // set
USART1->CR3 &= ~USART_CR3_UCESM;   // clear
if (USART1->CR3 & USART_CR3_UCESM) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableClockInStopMode]], [[LL_USART_EnableClockInStopMode]], [[LL_USART_IsClockEnabledInStopMode]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
