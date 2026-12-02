---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 8bfb7481210e
---
# GPIOC_ODR

**GPIO port output data register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x014` |
| Address | GPIOC: `0x48000814`, GPIOD: `0x48000C14` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOC->ODR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOC_ODR.ODR15|ODR15]] | read-write | Port output data (y = 0..15) |
| [14] | [[GPIOC_ODR.ODR14|ODR14]] | read-write | Port output data (y = 0..15) |
| [13] | [[GPIOC_ODR.ODR13|ODR13]] | read-write | Port output data (y = 0..15) |
| [12] | [[GPIOC_ODR.ODR12|ODR12]] | read-write | Port output data (y = 0..15) |
| [11] | [[GPIOC_ODR.ODR11|ODR11]] | read-write | Port output data (y = 0..15) |
| [10] | [[GPIOC_ODR.ODR10|ODR10]] | read-write | Port output data (y = 0..15) |
| [9] | [[GPIOC_ODR.ODR9|ODR9]] | read-write | Port output data (y = 0..15) |
| [8] | [[GPIOC_ODR.ODR8|ODR8]] | read-write | Port output data (y = 0..15) |
| [7] | [[GPIOC_ODR.ODR7|ODR7]] | read-write | Port output data (y = 0..15) |
| [6] | [[GPIOC_ODR.ODR6|ODR6]] | read-write | Port output data (y = 0..15) |
| [5] | [[GPIOC_ODR.ODR5|ODR5]] | read-write | Port output data (y = 0..15) |
| [4] | [[GPIOC_ODR.ODR4|ODR4]] | read-write | Port output data (y = 0..15) |
| [3] | [[GPIOC_ODR.ODR3|ODR3]] | read-write | Port output data (y = 0..15) |
| [2] | [[GPIOC_ODR.ODR2|ODR2]] | read-write | Port output data (y = 0..15) |
| [1] | [[GPIOC_ODR.ODR1|ODR1]] | read-write | Port output data (y = 0..15) |
| [0] | [[GPIOC_ODR.ODR0|ODR0]] | read-write | Port output data (y = 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
