---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: ab882a4d8158
---
# I2C1_OAR1

**Own address register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x008` |
| Address | I2C1: `0x40005408`, I2C2: `0x40005808`, I2C3: `0x40005C08` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->OAR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[I2C1_OAR1.OA1EN|OA1EN]] | read-write | Own Address 1 enable |
| [10] | [[I2C1_OAR1.OA1MODE|OA1MODE]] | read-write | Own Address 1 10-bit mode |
| [9:0] | [[I2C1_OAR1.OA1|OA1]] | read-write | Interface address |

## Driver functions that use it
[[LL_I2C_DisableOwnAddress1]], [[LL_I2C_EnableOwnAddress1]], [[LL_I2C_IsEnabledOwnAddress1]], [[LL_I2C_SetOwnAddress1]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
