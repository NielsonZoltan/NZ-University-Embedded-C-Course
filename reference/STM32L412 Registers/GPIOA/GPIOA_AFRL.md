---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: e115be7eda4a
---
# GPIOA_AFRL

**GPIO alternate function low register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x020` |
| Address | GPIOA: `0x48000020` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[GPIOA_AFRL.AFRL7|AFRL7]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [27:24] | [[GPIOA_AFRL.AFRL6|AFRL6]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [23:20] | [[GPIOA_AFRL.AFRL5|AFRL5]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [19:16] | [[GPIOA_AFRL.AFRL4|AFRL4]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [15:12] | [[GPIOA_AFRL.AFRL3|AFRL3]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [11:8] | [[GPIOA_AFRL.AFRL2|AFRL2]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [7:4] | [[GPIOA_AFRL.AFRL1|AFRL1]] | read-write | Alternate function selection for port x bit y (y = 0..7) |
| [3:0] | [[GPIOA_AFRL.AFRL0|AFRL0]] | read-write | Alternate function selection for port x bit y (y = 0..7) |

## Driver functions that use it
[[LL_GPIO_GetAFPin_0_7]], [[LL_GPIO_SetAFPin_0_7]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
