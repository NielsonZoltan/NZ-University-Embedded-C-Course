---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: d74983b6725a
---
# GPIOC_IDR

**GPIO port input data register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x010` |
| Address | GPIOC: `0x48000810`, GPIOD: `0x48000C10` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `GPIOC->IDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOC_IDR.IDR15|IDR15]] | read-only | Port input data (y = 0..15) |
| [14] | [[GPIOC_IDR.IDR14|IDR14]] | read-only | Port input data (y = 0..15) |
| [13] | [[GPIOC_IDR.IDR13|IDR13]] | read-only | Port input data (y = 0..15) |
| [12] | [[GPIOC_IDR.IDR12|IDR12]] | read-only | Port input data (y = 0..15) |
| [11] | [[GPIOC_IDR.IDR11|IDR11]] | read-only | Port input data (y = 0..15) |
| [10] | [[GPIOC_IDR.IDR10|IDR10]] | read-only | Port input data (y = 0..15) |
| [9] | [[GPIOC_IDR.IDR9|IDR9]] | read-only | Port input data (y = 0..15) |
| [8] | [[GPIOC_IDR.IDR8|IDR8]] | read-only | Port input data (y = 0..15) |
| [7] | [[GPIOC_IDR.IDR7|IDR7]] | read-only | Port input data (y = 0..15) |
| [6] | [[GPIOC_IDR.IDR6|IDR6]] | read-only | Port input data (y = 0..15) |
| [5] | [[GPIOC_IDR.IDR5|IDR5]] | read-only | Port input data (y = 0..15) |
| [4] | [[GPIOC_IDR.IDR4|IDR4]] | read-only | Port input data (y = 0..15) |
| [3] | [[GPIOC_IDR.IDR3|IDR3]] | read-only | Port input data (y = 0..15) |
| [2] | [[GPIOC_IDR.IDR2|IDR2]] | read-only | Port input data (y = 0..15) |
| [1] | [[GPIOC_IDR.IDR1|IDR1]] | read-only | Port input data (y = 0..15) |
| [0] | [[GPIOC_IDR.IDR0|IDR0]] | read-only | Port input data (y = 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
