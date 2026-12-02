---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: ea9710d3d313
---
# GPIOB_AFRL

**GPIO alternate function low register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOB|GPIOB]] |
| Offset | `0x020` |
| Address | GPIOB: `0x48000420` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[GPIOB_AFRL.AFRL7|AFRL7]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [27:24] | [[GPIOB_AFRL.AFRL6|AFRL6]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [23:20] | [[GPIOB_AFRL.AFRL5|AFRL5]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [19:16] | [[GPIOB_AFRL.AFRL4|AFRL4]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [15:12] | [[GPIOB_AFRL.AFRL3|AFRL3]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [11:8] | [[GPIOB_AFRL.AFRL2|AFRL2]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [7:4] | [[GPIOB_AFRL.AFRL1|AFRL1]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [3:0] | [[GPIOB_AFRL.AFRL0|AFRL0]] | read-write | Alternate function selection for port x bit y (y = 0..7) |

## Related
- [[STM32L412 GPIOB]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
