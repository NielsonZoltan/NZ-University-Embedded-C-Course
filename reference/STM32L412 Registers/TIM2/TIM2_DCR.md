---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 115448dc834f
---
# TIM2_DCR

**DMA control register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x048` |
| Address | TIM2: `0x40000048` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->DCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12:8] | [[TIM2_DCR.DBL|DBL]] | read-write | DMA burst length |
| [4:0] | [[TIM2_DCR.DBA|DBA]] | read-write | DMA base address |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
