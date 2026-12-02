---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 795752f16095
---
# RCC_CRRCR

**Clock recovery RC register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x098` |
| Address | RCC: `0x40021098` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RCC->CRRCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:7] | [[RCC_CRRCR.HSI48CAL|HSI48CAL]] | read-only | HSI48 clock calibration |
| [1] | [[RCC_CRRCR.HSI48RDY|HSI48RDY]] | read-only | HSI48 clock ready flag |
| [0] | [[RCC_CRRCR.HSI48ON|HSI48ON]] | read-write | HSI48 clock enable |

## Driver functions that use it
[[LL_RCC_HSI48_Disable]], [[LL_RCC_HSI48_Enable]], [[LL_RCC_HSI48_GetCalibration]], [[LL_RCC_HSI48_IsReady]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
