---
tags: [reference, register, stm32l412, crc]
status: stub
gen: 8994802842de
---
# CRC_POL

**polynomial**

| | |
|---|---|
| Peripheral | [[STM32L412 CRC|CRC]] |
| Offset | `0x014` |
| Address | CRC: `0x40023014` |
| Reset value | `0x04C11DB7` |
| Access | read-write |
| In C (CMSIS) | `CRC->POL` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[CRC_POL.Polynomialcoefficients|Polynomialcoefficients]] | read-write | Programmable polynomial |

## Driver functions that use it
[[LL_CRC_GetPolynomialCoef]], [[LL_CRC_SetPolynomialCoef]]

## Related
- [[STM32L412 CRC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
