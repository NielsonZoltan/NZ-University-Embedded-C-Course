---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 688172c45336
---
# TIM15_RCR

**repetition counter register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x030` |
| Address | TIM15: `0x40014030` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->RCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:0] | [[TIM15_RCR.REP|REP]] | read-write | Repetition counter value |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
