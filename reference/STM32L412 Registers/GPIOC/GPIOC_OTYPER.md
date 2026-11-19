---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 8a3e6d018bec
---
# GPIOC_OTYPER

**GPIO port output type register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x004` |
| Address | GPIOC: `0x48000804`, GPIOD: `0x48000C04` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOC->OTYPER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOC_OTYPER.OT15|OT15]] | read-write | Port x configuration bits (y = 0..15) |
| [14] | [[GPIOC_OTYPER.OT14|OT14]] | read-write | Port x configuration bits (y = 0..15) |
| [13] | [[GPIOC_OTYPER.OT13|OT13]] | read-write | Port x configuration bits (y = 0..15) |
| [12] | [[GPIOC_OTYPER.OT12|OT12]] | read-write | Port x configuration bits (y = 0..15) |
| [11] | [[GPIOC_OTYPER.OT11|OT11]] | read-write | Port x configuration bits (y = 0..15) |
| [10] | [[GPIOC_OTYPER.OT10|OT10]] | read-write | Port x configuration bits (y = 0..15) |
| [9] | [[GPIOC_OTYPER.OT9|OT9]] | read-write | Port x configuration bits (y = 0..15) |
| [8] | [[GPIOC_OTYPER.OT8|OT8]] | read-write | Port x configuration bits (y = 0..15) |
| [7] | [[GPIOC_OTYPER.OT7|OT7]] | read-write | Port x configuration bits (y = 0..15) |
| [6] | [[GPIOC_OTYPER.OT6|OT6]] | read-write | Port x configuration bits (y = 0..15) |
| [5] | [[GPIOC_OTYPER.OT5|OT5]] | read-write | Port x configuration bits (y = 0..15) |
| [4] | [[GPIOC_OTYPER.OT4|OT4]] | read-write | Port x configuration bits (y = 0..15) |
| [3] | [[GPIOC_OTYPER.OT3|OT3]] | read-write | Port x configuration bits (y = 0..15) |
| [2] | [[GPIOC_OTYPER.OT2|OT2]] | read-write | Port x configuration bits (y = 0..15) |
| [1] | [[GPIOC_OTYPER.OT1|OT1]] | read-write | Port x configuration bits (y = 0..15) |
| [0] | [[GPIOC_OTYPER.OT0|OT0]] | read-write | Port x configuration bits (y = 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
