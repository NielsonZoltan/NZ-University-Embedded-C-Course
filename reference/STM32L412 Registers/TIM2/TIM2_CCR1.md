---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 0d11186c6f68
---
# TIM2_CCR1

**capture/compare register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x034` |
| Address | TIM2: `0x40000034` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CCR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:16] | [[TIM2_CCR1.CCR1_H|CCR1_H]] | read-write | High Capture/Compare 1 value (TIM2 only) |
| [15:0] | [[TIM2_CCR1.CCR1_L|CCR1_L]] | read-write | Low Capture/Compare 1 value |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
