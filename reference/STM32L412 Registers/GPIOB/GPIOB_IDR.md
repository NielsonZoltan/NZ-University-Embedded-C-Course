---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: db3898cc34e1
---
# GPIOB_IDR

**GPIO port input data register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOB|GPIOB]] |
| Offset | `0x010` |
| Address | GPIOB: `0x48000410` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `GPIOB->IDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOB_IDR.IDR15|IDR15]] | read-only | Port input data (y = 0..15) |
| [14] | [[GPIOB_IDR.IDR14|IDR14]] | read-only | Port input data (y = 0..15) |
| [13] | [[GPIOB_IDR.IDR13|IDR13]] | read-only | Port input data (y = 0..15) |
| [12] | [[GPIOB_IDR.IDR12|IDR12]] | read-only | Port input data (y = 0..15) |
| [11] | [[GPIOB_IDR.IDR11|IDR11]] | read-only | Port input data (y = 0..15) |
| [10] | [[GPIOB_IDR.IDR10|IDR10]] | read-only | Port input data (y = 0..15) |
| [9] | [[GPIOB_IDR.IDR9|IDR9]] | read-only | Port input data (y = 0..15) |
| [8] | [[GPIOB_IDR.IDR8|IDR8]] | read-only | Port input data (y = 0..15) |
| [7] | [[GPIOB_IDR.IDR7|IDR7]] | read-only | Port input data (y = 0..15) |
| [6] | [[GPIOB_IDR.IDR6|IDR6]] | read-only | Port input data (y = 0..15) |
| [5] | [[GPIOB_IDR.IDR5|IDR5]] | read-only | Port input data (y = 0..15) |
| [4] | [[GPIOB_IDR.IDR4|IDR4]] | read-only | Port input data (y = 0..15) |
| [3] | [[GPIOB_IDR.IDR3|IDR3]] | read-only | Port input data (y = 0..15) |
| [2] | [[GPIOB_IDR.IDR2|IDR2]] | read-only | Port input data (y = 0..15) |
| [1] | [[GPIOB_IDR.IDR1|IDR1]] | read-only | Port input data (y = 0..15) |
| [0] | [[GPIOB_IDR.IDR0|IDR0]] | read-only | Port input data (y = 0..15) |

## Related
- [[STM32L412 GPIOB]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
