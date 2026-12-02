---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 7a7946e3f4b1
---
# GPIOC_AFRH

**GPIO alternate function high register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x024` |
| Address | GPIOC: `0x48000824`, GPIOD: `0x48000C24` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[GPIOC_AFRH.AFRH15|AFRH15]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [27:24] | [[GPIOC_AFRH.AFRH14|AFRH14]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [23:20] | [[GPIOC_AFRH.AFRH13|AFRH13]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [19:16] | [[GPIOC_AFRH.AFRH12|AFRH12]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [15:12] | [[GPIOC_AFRH.AFRH11|AFRH11]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [11:8] | [[GPIOC_AFRH.AFRH10|AFRH10]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [7:4] | [[GPIOC_AFRH.AFRH9|AFRH9]] | read-write | Alternate function selection for port x bit y (y = 8..15) |
| [3:0] | [[GPIOC_AFRH.AFRH8|AFRH8]] | read-write | Alternate function selection for port x bit y (y = 8..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
