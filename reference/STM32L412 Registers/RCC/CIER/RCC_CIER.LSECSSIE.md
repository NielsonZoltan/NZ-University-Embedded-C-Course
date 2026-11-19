---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 27ae83489c6c
---
# RCC_CIER.LSECSSIE

**LSE clock security system interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_LSECSSIE`, `RCC_CIER_LSECSSIE_Msk`, `RCC_CIER_LSECSSIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_LSECSSIE;    // set
RCC->CIER &= ~RCC_CIER_LSECSSIE;   // clear
if (RCC->CIER & RCC_CIER_LSECSSIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_LSECSS]], [[LL_RCC_EnableIT_LSECSS]], [[LL_RCC_IsEnabledIT_LSECSS]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
