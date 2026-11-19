---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 8ef72d7ce75e
---
# GPIOH_AFRH

**GPIO alternate function high register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOH|GPIOH]] |
| Offset | `0x024` |
| Address | GPIOH: `0x48001C24` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[GPIOH_AFRH.AFRH15|AFRH15]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [27:24] | [[GPIOH_AFRH.AFRH14|AFRH14]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [23:20] | [[GPIOH_AFRH.AFRH13|AFRH13]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [19:16] | [[GPIOH_AFRH.AFRH12|AFRH12]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [15:12] | [[GPIOH_AFRH.AFRH11|AFRH11]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [11:8] | [[GPIOH_AFRH.AFRH10|AFRH10]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [7:4] | [[GPIOH_AFRH.AFRH9|AFRH9]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [3:0] | [[GPIOH_AFRH.AFRH8|AFRH8]] | read-write | Alternate function selection for port x bit y (y = 8..15) |

## Related
- [[STM32L412 GPIOH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
