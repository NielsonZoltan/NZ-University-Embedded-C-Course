---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 3d7ba6657c4e
---
# PWR_PDCRH

**Power Port H pull-down control register**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x05C` |
| Address | PWR: `0x4000705C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->PDCRH` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3] | [[PWR_PDCRH.PD3|PD3]] | read-write | Port H pull-down bit y (y=0..1) |
| [1] | [[PWR_PDCRH.PD1|PD1]] | read-write | Port H pull-down bit y (y=0..1) |
| [0] | [[PWR_PDCRH.PD0|PD0]] | read-write | Port H pull-down bit y (y=0..1) |

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
