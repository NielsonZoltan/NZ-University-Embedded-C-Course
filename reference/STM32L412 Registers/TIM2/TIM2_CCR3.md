---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 14306f2f4815
---
# TIM2_CCR3

**capture/compare register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x03C` |
| Address | TIM2: `0x4000003C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CCR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[TIM2_CCR3.CCR3_H|CCR3_H]] | read-write | High Capture/Compare value (TIM2 only) |
| [15:0] | [[TIM2_CCR3.CCR3_L|CCR3_L]] | read-write | Low Capture/Compare value |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
