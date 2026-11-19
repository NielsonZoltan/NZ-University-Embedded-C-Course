---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 9a889b63498f
---
# TIM2_CCR2

**capture/compare register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x038` |
| Address | TIM2: `0x40000038` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CCR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[TIM2_CCR2.CCR2_H|CCR2_H]] | read-write | High Capture/Compare 2 value (TIM2 only) |
| [15:0] | [[TIM2_CCR2.CCR2_L|CCR2_L]] | read-write | Low Capture/Compare 2 value |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
