---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 956949cb03b5
---
# TIM2_CCR4

**capture/compare register 4**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x040` |
| Address | TIM2: `0x40000040` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CCR4` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[TIM2_CCR4.CCR4_H|CCR4_H]] | read-write | High Capture/Compare value (TIM2 only) |
| [15:0] | [[TIM2_CCR4.CCR4_L|CCR4_L]] | read-write | Low Capture/Compare value |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
