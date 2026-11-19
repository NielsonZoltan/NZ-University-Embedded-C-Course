---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: 66fa71099635
---
# I2C1_RXDR

**Receive data register**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x024` |
| Address | I2C1: `0x40005424`, I2C2: `0x40005824`, I2C3: `0x40005C24` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `I2C1->RXDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[I2C1_RXDR.RXDATA|RXDATA]] | read-only | 8-bit receive data |

## Driver functions that use it
[[LL_I2C_DMA_GetRegAddr]], [[LL_I2C_ReceiveData8]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
