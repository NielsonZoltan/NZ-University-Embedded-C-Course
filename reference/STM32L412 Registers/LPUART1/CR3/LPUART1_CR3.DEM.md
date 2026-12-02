---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: db298cb45e0f
---
# LPUART1_CR3.DEM

**Driver enable mode**

| | |
|---|---|
| Register | [[LPUART1_CR3]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_DEM`, `USART_CR3_DEM_Msk`, `USART_CR3_DEM_Pos` |

## In C
```c
LPUART1->CR3 |= USART_CR3_DEM;    // set
LPUART1->CR3 &= ~USART_CR3_DEM;   // clear
if (LPUART1->CR3 & USART_CR3_DEM) { }  // test
```

## Driver functions that use it
[[LL_LPUART_DisableDEMode]], [[LL_LPUART_EnableDEMode]], [[LL_LPUART_IsEnabledDEMode]]

## Related
- [[LPUART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
