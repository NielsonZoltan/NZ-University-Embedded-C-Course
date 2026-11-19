---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 4d3845aa1b04
---
# RCC_CCIPR2

**Peripherals independent clock configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x09C` |
| Address | RCC: `0x4002109C` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [1] | [[RCC_CCIPR2.I2C4SEL_1|I2C4SEL_1]] | read-only | I2C4 clock source selection |
| [0] | [[RCC_CCIPR2.I2C4SEL_0|I2C4SEL_0]] | read-write | I2C4 clock source selection |

## Driver functions that use it
[[LL_RCC_GetDFSDMAudioClockSource]], [[LL_RCC_GetDFSDMClockSource]], [[LL_RCC_GetDSIClockSource]], [[LL_RCC_GetLTDCClockSource]], [[LL_RCC_GetOCTOSPIClockSource]], [[LL_RCC_GetSAIClockSource]], [[LL_RCC_GetSDMMCKernelClockSource]], [[LL_RCC_PLLSAI2_ConfigDomain_LTDC]], [[LL_RCC_PLLSAI2_GetDIVR]], [[LL_RCC_SetDFSDMAudioClockSource]], [[LL_RCC_SetDFSDMClockSource]], [[LL_RCC_SetDSIClockSource]], [[LL_RCC_SetLTDCClockSource]], [[LL_RCC_SetOCTOSPIClockSource]], [[LL_RCC_SetSAIClockSource]], [[LL_RCC_SetSDMMCKernelClockSource]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
