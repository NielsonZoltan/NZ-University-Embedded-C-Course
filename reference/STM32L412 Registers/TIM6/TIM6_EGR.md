---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 5fe2b33690e1
---
# TIM6_EGR

**event generation register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM6|TIM6]] |
| Offset | `0x014` |
| Address | TIM6: `0x40001014` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `TIM6->EGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [0] | [[TIM6_EGR.UG|UG]] | write-only | Update generation |

## Related
- [[STM32L412 TIM6]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
