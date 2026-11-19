---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 50fb6cfb5606
---
# TIM15_EGR

**event generation register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x014` |
| Address | TIM15: `0x40014014` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `TIM15->EGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[TIM15_EGR.BG|BG]] | write-only | Break generation |
| [6] | [[TIM15_EGR.TG|TG]] | write-only | Trigger generation |
| [5] | [[TIM15_EGR.COMG|COMG]] | write-only | Capture/Compare control update generation |
| [2] | [[TIM15_EGR.CC2G|CC2G]] | write-only | Capture/Compare 2 generation |
| [1] | [[TIM15_EGR.CC1G|CC1G]] | write-only | Capture/compare 1 generation |
| [0] | [[TIM15_EGR.UG|UG]] | write-only | Update generation |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
