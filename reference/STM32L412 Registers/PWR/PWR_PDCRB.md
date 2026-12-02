---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 6765f38fe707
---
# PWR_PDCRB

**Power Port B pull-down control register**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x02C` |
| Address | PWR: `0x4000702C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->PDCRB` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[PWR_PDCRB.PD15|PD15]] | read-write | Port B pull-down bit y (y=0..15) |
| [14] | [[PWR_PDCRB.PD14|PD14]] | read-write | Port B pull-down bit y (y=0..15) |
| [13] | [[PWR_PDCRB.PD13|PD13]] | read-write | Port B pull-down bit y (y=0..15) |
| [12] | [[PWR_PDCRB.PD12|PD12]] | read-write | Port B pull-down bit y (y=0..15) |
| [11] | [[PWR_PDCRB.PD11|PD11]] | read-write | Port B pull-down bit y (y=0..15) |
| [10] | [[PWR_PDCRB.PD10|PD10]] | read-write | Port B pull-down bit y (y=0..15) |
| [9] | [[PWR_PDCRB.PD9|PD9]] | read-write | Port B pull-down bit y (y=0..15) |
| [8] | [[PWR_PDCRB.PD8|PD8]] | read-write | Port B pull-down bit y (y=0..15) |
| [7] | [[PWR_PDCRB.PD7|PD7]] | read-write | Port B pull-down bit y (y=0..15) |
| [6] | [[PWR_PDCRB.PD6|PD6]] | read-write | Port B pull-down bit y (y=0..15) |
| [5] | [[PWR_PDCRB.PD5|PD5]] | read-write | Port B pull-down bit y (y=0..15) |
| [3] | [[PWR_PDCRB.PD3|PD3]] | read-write | Port B pull-down bit y (y=0..15) |
| [2] | [[PWR_PDCRB.PD2|PD2]] | read-write | Port B pull-down bit y (y=0..15) |
| [1] | [[PWR_PDCRB.PD1|PD1]] | read-write | Port B pull-down bit y (y=0..15) |
| [0] | [[PWR_PDCRB.PD0|PD0]] | read-write | Port B pull-down bit y (y=0..15) |

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
