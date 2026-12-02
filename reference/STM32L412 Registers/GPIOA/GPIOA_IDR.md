---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 39ed50b91af8
---
# GPIOA_IDR

**GPIO port input data register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x010` |
| Address | GPIOA: `0x48000010` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `GPIOA->IDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOA_IDR.IDR15|IDR15]] | read-only | Port input data (y = 0..15) |
| [14] | [[GPIOA_IDR.IDR14|IDR14]] | read-only | Port input data (y = 0..15) |
| [13] | [[GPIOA_IDR.IDR13|IDR13]] | read-only | Port input data (y = 0..15) |
| [12] | [[GPIOA_IDR.IDR12|IDR12]] | read-only | Port input data (y = 0..15) |
| [11] | [[GPIOA_IDR.IDR11|IDR11]] | read-only | Port input data (y = 0..15) |
| [10] | [[GPIOA_IDR.IDR10|IDR10]] | read-only | Port input data (y = 0..15) |
| [9] | [[GPIOA_IDR.IDR9|IDR9]] | read-only | Port input data (y = 0..15) |
| [8] | [[GPIOA_IDR.IDR8|IDR8]] | read-only | Port input data (y = 0..15) |
| [7] | [[GPIOA_IDR.IDR7|IDR7]] | read-only | Port input data (y = 0..15) |
| [6] | [[GPIOA_IDR.IDR6|IDR6]] | read-only | Port input data (y = 0..15) |
| [5] | [[GPIOA_IDR.IDR5|IDR5]] | read-only | Port input data (y = 0..15) |
| [4] | [[GPIOA_IDR.IDR4|IDR4]] | read-only | Port input data (y = 0..15) |
| [3] | [[GPIOA_IDR.IDR3|IDR3]] | read-only | Port input data (y = 0..15) |
| [2] | [[GPIOA_IDR.IDR2|IDR2]] | read-only | Port input data (y = 0..15) |
| [1] | [[GPIOA_IDR.IDR1|IDR1]] | read-only | Port input data (y = 0..15) |
| [0] | [[GPIOA_IDR.IDR0|IDR0]] | read-only | Port input data (y = 0..15) |

## Driver functions that use it
[[LL_GPIO_IsInputPinSet]], [[LL_GPIO_ReadInputPort]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
