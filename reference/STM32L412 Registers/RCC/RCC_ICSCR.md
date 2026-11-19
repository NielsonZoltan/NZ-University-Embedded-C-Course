---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 2e702f36019d
---
# RCC_ICSCR

**Internal clock sources calibration register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x004` |
| Address | RCC: `0x40021004` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RCC->ICSCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28:24] | [[RCC_ICSCR.HSITRIM|HSITRIM]] | read-write | HSI clock trimming |
| [23:16] | [[RCC_ICSCR.HSICAL|HSICAL]] | read-only | HSI clock calibration |
| [15:8] | [[RCC_ICSCR.MSITRIM|MSITRIM]] | read-write | MSI clock trimming |
| [7:0] | [[RCC_ICSCR.MSICAL|MSICAL]] | read-only | MSI clock calibration |

## Driver functions that use it
[[LL_RCC_HSI_GetCalibTrimming]], [[LL_RCC_HSI_GetCalibration]], [[LL_RCC_HSI_SetCalibTrimming]], [[LL_RCC_MSI_GetCalibTrimming]], [[LL_RCC_MSI_GetCalibration]], [[LL_RCC_MSI_SetCalibTrimming]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
