---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 9afded43a4dd
---
# TIM15_BDTR

**break and dead-time register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x044` |
| Address | TIM15: `0x40014044` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->BDTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[TIM15_BDTR.MOE|MOE]] | read-write | Main output enable |
| [14] | [[TIM15_BDTR.AOE|AOE]] | read-write | Automatic output enable |
| [13] | [[TIM15_BDTR.BKP|BKP]] | read-write | Break polarity |
| [12] | [[TIM15_BDTR.BKE|BKE]] | read-write | Break enable |
| [11] | [[TIM15_BDTR.OSSR|OSSR]] | read-write | Off-state selection for Run mode |
| [10] | [[TIM15_BDTR.OSSI|OSSI]] | read-write | Off-state selection for Idle mode |
| [9:8] | [[TIM15_BDTR.LOCK|LOCK]] | read-write | Lock configuration |
| [7:0] | [[TIM15_BDTR.DTG|DTG]] | read-write | Dead-time generator setup |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
