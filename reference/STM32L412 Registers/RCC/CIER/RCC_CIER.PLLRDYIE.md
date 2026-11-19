---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: c442b5dc099e
---
# RCC_CIER.PLLRDYIE

**PLL ready interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_PLLRDYIE`, `RCC_CIER_PLLRDYIE_Msk`, `RCC_CIER_PLLRDYIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_PLLRDYIE;    // set
RCC->CIER &= ~RCC_CIER_PLLRDYIE;   // clear
if (RCC->CIER & RCC_CIER_PLLRDYIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_PLLRDY]], [[LL_RCC_EnableIT_PLLRDY]], [[LL_RCC_IsEnabledIT_PLLRDY]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
