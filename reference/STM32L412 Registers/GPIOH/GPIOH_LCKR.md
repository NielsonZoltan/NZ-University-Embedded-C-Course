---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: d5f78e88734a
---
# GPIOH_LCKR

**GPIO port configuration lock register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOH|GPIOH]] |
| Offset | `0x01C` |
| Address | GPIOH: `0x48001C1C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOH->LCKR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[GPIOH_LCKR.LCKK|LCKK]] | read-write | Port x lock bit y (y= 0..15) |
| [15] | [[GPIOH_LCKR.LCK15|LCK15]] | read-write | Port x lock bit y (y= 0..15) |
| [14] | [[GPIOH_LCKR.LCK14|LCK14]] | read-write | Port x lock bit y (y= 0..15) |
| [13] | [[GPIOH_LCKR.LCK13|LCK13]] | read-write | Port x lock bit y (y= 0..15) |
| [12] | [[GPIOH_LCKR.LCK12|LCK12]] | read-write | Port x lock bit y (y= 0..15) |
| [11] | [[GPIOH_LCKR.LCK11|LCK11]] | read-write | Port x lock bit y (y= 0..15) |
| [10] | [[GPIOH_LCKR.LCK10|LCK10]] | read-write | Port x lock bit y (y= 0..15) |
| [9] | [[GPIOH_LCKR.LCK9|LCK9]] | read-write | Port x lock bit y (y= 0..15) |
| [8] | [[GPIOH_LCKR.LCK8|LCK8]] | read-write | Port x lock bit y (y= 0..15) |
| [7] | [[GPIOH_LCKR.LCK7|LCK7]] | read-write | Port x lock bit y (y= 0..15) |
| [6] | [[GPIOH_LCKR.LCK6|LCK6]] | read-write | Port x lock bit y (y= 0..15) |
| [5] | [[GPIOH_LCKR.LCK5|LCK5]] | read-write | Port x lock bit y (y= 0..15) |
| [4] | [[GPIOH_LCKR.LCK4|LCK4]] | read-write | Port x lock bit y (y= 0..15) |
| [3] | [[GPIOH_LCKR.LCK3|LCK3]] | read-write | Port x lock bit y (y= 0..15) |
| [2] | [[GPIOH_LCKR.LCK2|LCK2]] | read-write | Port x lock bit y (y= 0..15) |
| [1] | [[GPIOH_LCKR.LCK1|LCK1]] | read-write | Port x lock bit y (y= 0..15) |
| [0] | [[GPIOH_LCKR.LCK0|LCK0]] | read-write | Port x lock bit y (y= 0..15) |

## Related
- [[STM32L412 GPIOH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
