---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: c0b31576df57
---
# GPIOB_LCKR

**GPIO port configuration lock register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOB|GPIOB]] |
| Offset | `0x01C` |
| Address | GPIOB: `0x4800041C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOB->LCKR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[GPIOB_LCKR.LCKK|LCKK]] | read-write | Port x lock bit y (y= 0..15) |
| [15] | [[GPIOB_LCKR.LCK15|LCK15]] | read-write | Port x lock bit y (y= 0..15) |
| [14] | [[GPIOB_LCKR.LCK14|LCK14]] | read-write | Port x lock bit y (y= 0..15) |
| [13] | [[GPIOB_LCKR.LCK13|LCK13]] | read-write | Port x lock bit y (y= 0..15) |
| [12] | [[GPIOB_LCKR.LCK12|LCK12]] | read-write | Port x lock bit y (y= 0..15) |
| [11] | [[GPIOB_LCKR.LCK11|LCK11]] | read-write | Port x lock bit y (y= 0..15) |
| [10] | [[GPIOB_LCKR.LCK10|LCK10]] | read-write | Port x lock bit y (y= 0..15) |
| [9] | [[GPIOB_LCKR.LCK9|LCK9]] | read-write | Port x lock bit y (y= 0..15) |
| [8] | [[GPIOB_LCKR.LCK8|LCK8]] | read-write | Port x lock bit y (y= 0..15) |
| [7] | [[GPIOB_LCKR.LCK7|LCK7]] | read-write | Port x lock bit y (y= 0..15) |
| [6] | [[GPIOB_LCKR.LCK6|LCK6]] | read-write | Port x lock bit y (y= 0..15) |
| [5] | [[GPIOB_LCKR.LCK5|LCK5]] | read-write | Port x lock bit y (y= 0..15) |
| [4] | [[GPIOB_LCKR.LCK4|LCK4]] | read-write | Port x lock bit y (y= 0..15) |
| [3] | [[GPIOB_LCKR.LCK3|LCK3]] | read-write | Port x lock bit y (y= 0..15) |
| [2] | [[GPIOB_LCKR.LCK2|LCK2]] | read-write | Port x lock bit y (y= 0..15) |
| [1] | [[GPIOB_LCKR.LCK1|LCK1]] | read-write | Port x lock bit y (y= 0..15) |
| [0] | [[GPIOB_LCKR.LCK0|LCK0]] | read-write | Port x lock bit y (y= 0..15) |

## Related
- [[STM32L412 GPIOB]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
