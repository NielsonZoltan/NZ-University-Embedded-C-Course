---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: c82904bf5b9d
---
# I2C1_OAR2

**Own address register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x00C` |
| Address | I2C1: `0x4000540C`, I2C2: `0x4000580C`, I2C3: `0x40005C0C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->OAR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[I2C1_OAR2.OA2EN|OA2EN]] | read-write | Own Address 2 enable |
| [10:8] | [[I2C1_OAR2.OA2MSK|OA2MSK]] | read-write | Own Address 2 masks |
| [7:1] | [[I2C1_OAR2.OA2|OA2]] | read-write | Interface address |

## Driver functions that use it
[[LL_I2C_DisableOwnAddress2]], [[LL_I2C_EnableOwnAddress2]], [[LL_I2C_IsEnabledOwnAddress2]], [[LL_I2C_SetOwnAddress2]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
