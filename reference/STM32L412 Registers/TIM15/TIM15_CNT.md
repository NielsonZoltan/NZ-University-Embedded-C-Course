---
tags: [reference, register, stm32l412, tim]
status: stub
gen: c138510373be
---
# TIM15_CNT

**counter**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x024` |
| Address | TIM15: `0x40014024` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `TIM15->CNT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[TIM15_CNT.UIFCPY|UIFCPY]] | read-only | UIF Copy |
| [15:0] | [[TIM15_CNT.CNT|CNT]] | read-write | counter value |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
