---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: d56a3daf346d
---
# I2C1_TXDR

**Transmit data register**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x028` |
| Address | I2C1: `0x40005428`, I2C2: `0x40005828`, I2C3: `0x40005C28` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->TXDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[I2C1_TXDR.TXDATA|TXDATA]] | read-write | 8-bit transmit data |

## Driver functions that use it
[[LL_I2C_TransmitData8]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
