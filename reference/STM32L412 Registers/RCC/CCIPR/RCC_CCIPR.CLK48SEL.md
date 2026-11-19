---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: b6aa76393de3
---
# RCC_CCIPR.CLK48SEL

**48 MHz clock source selection**

| | |
|---|---|
| Register | [[RCC_CCIPR]] |
| Bits | `[27:26]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CCIPR_CLK48SEL`, `RCC_CCIPR_CLK48SEL_Msk`, `RCC_CCIPR_CLK48SEL_Pos` |

## In C
```c
uint32_t v = (RCC->CCIPR & RCC_CCIPR_CLK48SEL_Msk) >> RCC_CCIPR_CLK48SEL_Pos;  // read
RCC->CCIPR = (RCC->CCIPR & ~RCC_CCIPR_CLK48SEL_Msk) | (new_value << RCC_CCIPR_CLK48SEL_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_GetRNGClockSource]], [[LL_RCC_GetSDMMCClockSource]], [[LL_RCC_GetUSBClockSource]], [[LL_RCC_SetRNGClockSource]], [[LL_RCC_SetSDMMCClockSource]], [[LL_RCC_SetUSBClockSource]]

## Related
- [[RCC_CCIPR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
