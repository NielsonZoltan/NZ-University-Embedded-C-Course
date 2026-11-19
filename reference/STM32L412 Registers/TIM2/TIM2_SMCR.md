---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 8394890e8765
---
# TIM2_SMCR

**slave mode control register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM2|TIM2]] |
| Offset | `0x008` |
| Address | TIM2: `0x40000008` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM2->SMCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[TIM2_SMCR.SMS_3|SMS_3]] | read-write | Slave mode selection - bit 3 |
| [15] | [[TIM2_SMCR.ETP|ETP]] | read-write | External trigger polarity |
| [14] | [[TIM2_SMCR.ECE|ECE]] | read-write | External clock enable |
| [13:12] | [[TIM2_SMCR.ETPS|ETPS]] | read-write | External trigger prescaler |
| [11:8] | [[TIM2_SMCR.ETF|ETF]] | read-write | External trigger filter |
| [7] | [[TIM2_SMCR.MSM|MSM]] | read-write | Master/Slave mode |
| [6:4] | [[TIM2_SMCR.TS|TS]] | read-write | Trigger selection |
| [3] | [[TIM2_SMCR.OCCS|OCCS]] | read-write | OCREF clear selection |
| [2:0] | [[TIM2_SMCR.SMS|SMS]] | read-write | Slave mode selection |

## Related
- [[STM32L412 TIM2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
