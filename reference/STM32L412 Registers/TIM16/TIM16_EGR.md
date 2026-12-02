---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 9b4f0fd26025
---
# TIM16_EGR

**event generation register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x014` |
| Address | TIM16: `0x40014414` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `TIM16->EGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[TIM16_EGR.BG|BG]] | write-only | Break generation |
| [5] | [[TIM16_EGR.COMG|COMG]] | write-only | Capture/Compare control update generation |
| [1] | [[TIM16_EGR.CC1G|CC1G]] | write-only | Capture/compare 1 generation |
| [0] | [[TIM16_EGR.UG|UG]] | write-only | Update generation |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
