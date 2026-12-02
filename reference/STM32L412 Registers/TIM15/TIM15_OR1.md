---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 08ccaba37874
---
# TIM15_OR1

**TIM15 option register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x050` |
| Address | TIM15: `0x40014050` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->OR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [2:1] | [[TIM15_OR1.ENCODER_MODE|ENCODER_MODE]] | read-write | Encoder mode |
| [0] | [[TIM15_OR1.TI1_RMP|TI1_RMP]] | read-write | Input capture 1 remap |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
