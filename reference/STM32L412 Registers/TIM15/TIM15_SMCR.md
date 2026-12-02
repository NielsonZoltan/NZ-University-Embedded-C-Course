---
tags: [reference, register, stm32l412, tim]
status: stub
gen: 76748b80a3ad
---
# TIM15_SMCR

**TIM15 slave mode control register**

| | |
|---|---|
| Peripheral | [[STM32L412 TIM15|TIM15]] |
| Offset | `0x008` |
| Address | TIM15: `0x40014008` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TIM15->SMCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[TIM15_SMCR.SMS_3|SMS_3]] | read-write | Slave mode selection - bit 3 |
| [7] | [[TIM15_SMCR.MSM|MSM]] | read-write | Master/slave mode |
| [6:4] | [[TIM15_SMCR.TS|TS]] | read-write | Trigger selection |
| [2:0] | [[TIM15_SMCR.SMS|SMS]] | read-write | Slave mode selection |

## Related
- [[STM32L412 TIM15]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
