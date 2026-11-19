---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 3c53200bf029
---
# TIM2_CNT

**counter**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x024` |
| Address | TIM2: `0x40000024` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->CNT` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[TIM2_CNT.CNT_31|CNT_31]] | read-write | Value depends on IUFREMAP in TIMx_CR1. |
| [30:16] | [[TIM2_CNT.CNT_M|CNT_M]] | read-write | Most significant part counter value |
| [15:0] | [[TIM2_CNT.CNT_L|CNT_L]] | read-write | Least significant part of counter value |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
