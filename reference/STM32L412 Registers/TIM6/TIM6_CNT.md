---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 3a1d5de29b37
---
# TIM6_CNT

**counter**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM6|TIM6]] |
| Offset | `0x024` |
| Address | TIM6: `0x40001024` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM6->CNT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[TIM6_CNT.UIFCPY|UIFCPY]] | read-write | UIF Copy |
| [15:0] | [[TIM6_CNT.CNT|CNT]] | read-write | Low counter value |

## Related
- [[STM32L412 TIM6]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
