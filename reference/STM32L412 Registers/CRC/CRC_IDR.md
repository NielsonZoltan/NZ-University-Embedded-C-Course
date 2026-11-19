---
tags: [reference, register, stm32l412, crc]
status: stub
gen: 21c5c50b3e3c
---
# CRC_IDR

**Independent data register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRC|CRC]] |
| Offset | `0x004` |
| Address | CRC: `0x40023004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `CRC->IDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[CRC_IDR.IDR|IDR]] | read-write | General-purpose 8-bit data register bits |

## Driver functions that use it
[[LL_CRC_Read_IDR]], [[LL_CRC_Write_IDR]]

## Related
- [[STM32L412 CRC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
