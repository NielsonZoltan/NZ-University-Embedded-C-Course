---
tags: [reference, register, stm32l412, tim]
status: stub
gen: dfb1eea5293e
---
# TIM1_DCR

**DMA control register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM1|TIM1]] |
| Offset | `0x048` |
| Address | TIM1: `0x40012C48` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM1->DCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [12:8] | [[TIM1_DCR.DBL|DBL]] | read-write | DMA burst length |
| [4:0] | [[TIM1_DCR.DBA|DBA]] | read-write | DMA base address |

## Driver functions that use it
[[LL_TIM_ConfigDMABurst]]

## Related
- [[STM32L412 TIM1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
