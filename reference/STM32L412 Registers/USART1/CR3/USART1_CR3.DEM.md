---
tags: [reference, bitfield, stm32l412, usart]
status: stub
gen: 4a749804e4a4
---
# USART1_CR3.DEM

**Driver enable mode**

| | |
|---|---|
| Register | [[USART1_CR3]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `USART_CR3_DEM`, `USART_CR3_DEM_Msk`, `USART_CR3_DEM_Pos` |

## In C
```c
USART1->CR3 |= USART_CR3_DEM;    // set
USART1->CR3 &= ~USART_CR3_DEM;   // clear
if (USART1->CR3 & USART_CR3_DEM) { }  // test
```

## Driver functions that use it
[[LL_USART_DisableDEMode]], [[LL_USART_EnableDEMode]], [[LL_USART_IsEnabledDEMode]]

## Related
- [[USART1_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
