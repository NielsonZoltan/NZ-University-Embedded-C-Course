---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: df802871e2ca
---
# GPIOC_LCKR

**GPIO port configuration lock register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x01C` |
| Address | GPIOC: `0x4800081C`, GPIOD: `0x48000C1C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOC->LCKR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[GPIOC_LCKR.LCKK|LCKK]] | read-write | Port x lock bit y (y= 0..15) |
| [15] | [[GPIOC_LCKR.LCK15|LCK15]] | read-write | Port x lock bit y (y= 0..15) |
| [14] | [[GPIOC_LCKR.LCK14|LCK14]] | read-write | Port x lock bit y (y= 0..15) |
| [13] | [[GPIOC_LCKR.LCK13|LCK13]] | read-write | Port x lock bit y (y= 0..15) |
| [12] | [[GPIOC_LCKR.LCK12|LCK12]] | read-write | Port x lock bit y (y= 0..15) |
| [11] | [[GPIOC_LCKR.LCK11|LCK11]] | read-write | Port x lock bit y (y= 0..15) |
| [10] | [[GPIOC_LCKR.LCK10|LCK10]] | read-write | Port x lock bit y (y= 0..15) |
| [9] | [[GPIOC_LCKR.LCK9|LCK9]] | read-write | Port x lock bit y (y= 0..15) |
| [8] | [[GPIOC_LCKR.LCK8|LCK8]] | read-write | Port x lock bit y (y= 0..15) |
| [7] | [[GPIOC_LCKR.LCK7|LCK7]] | read-write | Port x lock bit y (y= 0..15) |
| [6] | [[GPIOC_LCKR.LCK6|LCK6]] | read-write | Port x lock bit y (y= 0..15) |
| [5] | [[GPIOC_LCKR.LCK5|LCK5]] | read-write | Port x lock bit y (y= 0..15) |
| [4] | [[GPIOC_LCKR.LCK4|LCK4]] | read-write | Port x lock bit y (y= 0..15) |
| [3] | [[GPIOC_LCKR.LCK3|LCK3]] | read-write | Port x lock bit y (y= 0..15) |
| [2] | [[GPIOC_LCKR.LCK2|LCK2]] | read-write | Port x lock bit y (y= 0..15) |
| [1] | [[GPIOC_LCKR.LCK1|LCK1]] | read-write | Port x lock bit y (y= 0..15) |
| [0] | [[GPIOC_LCKR.LCK0|LCK0]] | read-write | Port x lock bit y (y= 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
