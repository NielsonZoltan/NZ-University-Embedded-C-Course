---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 7957b01864dd
---
# GPIOA_ODR

**GPIO port output data register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x014` |
| Address | GPIOA: `0x48000014` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOA->ODR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOA_ODR.ODR15|ODR15]] | read-write | Port output data (y = 0..15) |
| [14] | [[GPIOA_ODR.ODR14|ODR14]] | read-write | Port output data (y = 0..15) |
| [13] | [[GPIOA_ODR.ODR13|ODR13]] | read-write | Port output data (y = 0..15) |
| [12] | [[GPIOA_ODR.ODR12|ODR12]] | read-write | Port output data (y = 0..15) |
| [11] | [[GPIOA_ODR.ODR11|ODR11]] | read-write | Port output data (y = 0..15) |
| [10] | [[GPIOA_ODR.ODR10|ODR10]] | read-write | Port output data (y = 0..15) |
| [9] | [[GPIOA_ODR.ODR9|ODR9]] | read-write | Port output data (y = 0..15) |
| [8] | [[GPIOA_ODR.ODR8|ODR8]] | read-write | Port output data (y = 0..15) |
| [7] | [[GPIOA_ODR.ODR7|ODR7]] | read-write | Port output data (y = 0..15) |
| [6] | [[GPIOA_ODR.ODR6|ODR6]] | read-write | Port output data (y = 0..15) |
| [5] | [[GPIOA_ODR.ODR5|ODR5]] | read-write | Port output data (y = 0..15) |
| [4] | [[GPIOA_ODR.ODR4|ODR4]] | read-write | Port output data (y = 0..15) |
| [3] | [[GPIOA_ODR.ODR3|ODR3]] | read-write | Port output data (y = 0..15) |
| [2] | [[GPIOA_ODR.ODR2|ODR2]] | read-write | Port output data (y = 0..15) |
| [1] | [[GPIOA_ODR.ODR1|ODR1]] | read-write | Port output data (y = 0..15) |
| [0] | [[GPIOA_ODR.ODR0|ODR0]] | read-write | Port output data (y = 0..15) |

## Driver functions that use it
[[LL_GPIO_IsOutputPinSet]], [[LL_GPIO_ReadOutputPort]], [[LL_GPIO_TogglePin]], [[LL_GPIO_WriteOutputPort]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
