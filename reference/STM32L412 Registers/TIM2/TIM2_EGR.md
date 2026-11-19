---
tags: [reference, register, stm32l412, tim]
status: stub
gen: fa699dd6caa7
---
# TIM2_EGR

**event generation register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x014` |
| Address | TIM2: `0x40000014` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `TIM2->EGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [6] | [[TIM2_EGR.TG|TG]] | write-only | Trigger generation |
| [4] | [[TIM2_EGR.CC4G|CC4G]] | write-only | Capture/compare 4 generation |
| [3] | [[TIM2_EGR.CC3G|CC3G]] | write-only | Capture/compare 3 generation |
| [2] | [[TIM2_EGR.CC2G|CC2G]] | write-only | Capture/compare 2 generation |
| [1] | [[TIM2_EGR.CC1G|CC1G]] | write-only | Capture/compare 1 generation |
| [0] | [[TIM2_EGR.UG|UG]] | write-only | Update generation |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
