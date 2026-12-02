---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 05e68f84e1d1
---
# RCC_CR.MSIRGSEL

**MSI clock range selection**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[3]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_MSIRGSEL`, `RCC_CR_MSIRGSEL_Msk`, `RCC_CR_MSIRGSEL_Pos` |

## In C
```c
RCC->CR |= RCC_CR_MSIRGSEL;    // set
RCC->CR &= ~RCC_CR_MSIRGSEL;   // clear
if (RCC->CR & RCC_CR_MSIRGSEL) { }  // test
```

## Driver functions that use it
[[LL_RCC_MSI_EnableRangeSelection]], [[LL_RCC_MSI_IsEnabledRangeSelect]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
