---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 289283c3bd44
---
# PWR_PUCRA

**Power Port A pull-up control register**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x020` |
| Address | PWR: `0x40007020` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->PUCRA` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[PWR_PUCRA.PU15|PU15]] | read-write | Port A pull-up bit y (y=0..15) |
| [13] | [[PWR_PUCRA.PU13|PU13]] | read-write | Port A pull-up bit y (y=0..15) |
| [12] | [[PWR_PUCRA.PU12|PU12]] | read-write | Port A pull-up bit y (y=0..15) |
| [11] | [[PWR_PUCRA.PU11|PU11]] | read-write | Port A pull-up bit y (y=0..15) |
| [10] | [[PWR_PUCRA.PU10|PU10]] | read-write | Port A pull-up bit y (y=0..15) |
| [9] | [[PWR_PUCRA.PU9|PU9]] | read-write | Port A pull-up bit y (y=0..15) |
| [8] | [[PWR_PUCRA.PU8|PU8]] | read-write | Port A pull-up bit y (y=0..15) |
| [7] | [[PWR_PUCRA.PU7|PU7]] | read-write | Port A pull-up bit y (y=0..15) |
| [6] | [[PWR_PUCRA.PU6|PU6]] | read-write | Port A pull-up bit y (y=0..15) |
| [5] | [[PWR_PUCRA.PU5|PU5]] | read-write | Port A pull-up bit y (y=0..15) |
| [4] | [[PWR_PUCRA.PU4|PU4]] | read-write | Port A pull-up bit y (y=0..15) |
| [3] | [[PWR_PUCRA.PU3|PU3]] | read-write | Port A pull-up bit y (y=0..15) |
| [2] | [[PWR_PUCRA.PU2|PU2]] | read-write | Port A pull-up bit y (y=0..15) |
| [1] | [[PWR_PUCRA.PU1|PU1]] | read-write | Port A pull-up bit y (y=0..15) |
| [0] | [[PWR_PUCRA.PU0|PU0]] | read-write | Port A pull-up bit y (y=0..15) |

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
