---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: ad92ab529d3d
---
# I2C1_PECR

**PEC register**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x020` |
| Address | I2C1: `0x40005420`, I2C2: `0x40005820`, I2C3: `0x40005C20` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `I2C1->PECR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[I2C1_PECR.PEC|PEC]] | read-only | Packet error checking register |

## Driver functions that use it
[[LL_I2C_GetSMBusPEC]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
