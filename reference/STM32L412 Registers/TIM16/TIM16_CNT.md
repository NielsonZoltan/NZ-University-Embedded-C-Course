---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 57f0f5cdd20c
---
# TIM16_CNT

**counter**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x024` |
| Address | TIM16: `0x40014424` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `TIM16->CNT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[TIM16_CNT.UIFCPY|UIFCPY]] | read-only | UIF Copy |
| [15:0] | [[TIM16_CNT.CNT|CNT]] | read-write | counter value |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
