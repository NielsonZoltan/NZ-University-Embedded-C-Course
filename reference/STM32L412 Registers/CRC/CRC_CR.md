---
tags: [reference, register, stm32l412, crc]
status: stub
gen: 2856f8b5ea04
---
# CRC_CR

**Control register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRC|CRC]] |
| Offset | `0x008` |
| Address | CRC: `0x40023008` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `CRC->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[CRC_CR.REV_OUT|REV_OUT]] | read-write | Reverse output data |
| [6:5] | [[CRC_CR.REV_IN|REV_IN]] | read-write | Reverse input data |
| [4:3] | [[CRC_CR.POLYSIZE|POLYSIZE]] | read-write | Polynomial size |
| [0] | [[CRC_CR.RESET|RESET]] | write-only | RESET bit |

## Driver functions that use it
[[LL_CRC_GetInputDataReverseMode]], [[LL_CRC_GetOutputDataReverseMode]], [[LL_CRC_GetPolynomialSize]], [[LL_CRC_ResetCRCCalculationUnit]], [[LL_CRC_SetInputDataReverseMode]], [[LL_CRC_SetOutputDataReverseMode]], [[LL_CRC_SetPolynomialSize]]

## Related
- [[STM32L412 CRC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
