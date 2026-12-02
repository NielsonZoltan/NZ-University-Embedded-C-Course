---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 79cabe3c7bb9
---
# TIM16_BDTR

**break and dead-time register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM16|TIM16]] |
| Offset | `0x044` |
| Address | TIM16: `0x40014444` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM16->BDTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[TIM16_BDTR.MOE|MOE]] | read-write | Main output enable |
| [14] | [[TIM16_BDTR.AOE|AOE]] | read-write | Automatic output enable |
| [13] | [[TIM16_BDTR.BKP|BKP]] | read-write | Break polarity |
| [12] | [[TIM16_BDTR.BKE|BKE]] | read-write | Break enable |
| [11] | [[TIM16_BDTR.OSSR|OSSR]] | read-write | Off-state selection for Run mode |
| [10] | [[TIM16_BDTR.OSSI|OSSI]] | read-write | Off-state selection for Idle mode |
| [9:8] | [[TIM16_BDTR.LOCK|LOCK]] | read-write | Lock configuration |
| [7:0] | [[TIM16_BDTR.DTG|DTG]] | read-write | Dead-time generator setup |

## Related
- [[STM32L412 TIM16]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
