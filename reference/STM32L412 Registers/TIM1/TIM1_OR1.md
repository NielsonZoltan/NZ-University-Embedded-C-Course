---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 5eb25a84e4e6
---
# TIM1_OR1

**DMA address for full transfer**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x050` |
| Address | TIM1: `0x40012C50` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->OR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [4] | [[TIM1_OR1.TI1_RMP|TI1_RMP]] | read-write | Input Capture 1 remap |
| [1:0] | [[TIM1_OR1.ETR_ADC1_RMP|ETR_ADC1_RMP]] | read-write | External trigger remap on ADC1 analog watchdog |

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
