---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 46b4476fb2df
---
# PWR_PDCRA

**Power Port A pull-down control register**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x024` |
| Address | PWR: `0x40007024` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->PDCRA` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12] | [[PWR_PDCRA.PD12|PD12]] | read-write | Port A pull-down bit y (y=0..15) |
| [11] | [[PWR_PDCRA.PD11|PD11]] | read-write | Port A pull-down bit y (y=0..15) |
| [10] | [[PWR_PDCRA.PD10|PD10]] | read-write | Port A pull-down bit y (y=0..15) |
| [9] | [[PWR_PDCRA.PD9|PD9]] | read-write | Port A pull-down bit y (y=0..15) |
| [8] | [[PWR_PDCRA.PD8|PD8]] | read-write | Port A pull-down bit y (y=0..15) |
| [7] | [[PWR_PDCRA.PD7|PD7]] | read-write | Port A pull-down bit y (y=0..15) |
| [6] | [[PWR_PDCRA.PD6|PD6]] | read-write | Port A pull-down bit y (y=0..15) |
| [5] | [[PWR_PDCRA.PD5|PD5]] | read-write | Port A pull-down bit y (y=0..15) |
| [4] | [[PWR_PDCRA.PD4|PD4]] | read-write | Port A pull-down bit y (y=0..15) |
| [3] | [[PWR_PDCRA.PD3|PD3]] | read-write | Port A pull-down bit y (y=0..15) |
| [2] | [[PWR_PDCRA.PD2|PD2]] | read-write | Port A pull-down bit y (y=0..15) |
| [1] | [[PWR_PDCRA.PD1|PD1]] | read-write | Port A pull-down bit y (y=0..15) |
| [0] | [[PWR_PDCRA.PD0|PD0]] | read-write | Port A pull-down bit y (y=0..15) |

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
