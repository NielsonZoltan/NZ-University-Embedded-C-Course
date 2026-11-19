---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: b8746204345d
---
# PWR_PUCRH

**Power Port H pull-up control register**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x058` |
| Address | PWR: `0x40007058` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->PUCRH` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [3] | [[PWR_PUCRH.PU3|PU3]] | read-write | Port H pull-up bit y (y=0..1) |
| [1] | [[PWR_PUCRH.PU1|PU1]] | read-write | Port H pull-up bit y (y=0..1) |
| [0] | [[PWR_PUCRH.PU0|PU0]] | read-write | Port H pull-up bit y (y=0..1) |

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
