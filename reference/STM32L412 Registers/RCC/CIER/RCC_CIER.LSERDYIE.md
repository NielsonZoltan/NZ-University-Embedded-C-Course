---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 21a02d3d1bfb
---
# RCC_CIER.LSERDYIE

**LSE ready interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_LSERDYIE`, `RCC_CIER_LSERDYIE_Msk`, `RCC_CIER_LSERDYIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_LSERDYIE;    // set
RCC->CIER &= ~RCC_CIER_LSERDYIE;   // clear
if (RCC->CIER & RCC_CIER_LSERDYIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_LSERDY]], [[LL_RCC_EnableIT_LSERDY]], [[LL_RCC_IsEnabledIT_LSERDY]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
