---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 2dccc0dd1093
---
# GPIOA_OTYPER

**GPIO port output type register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x004` |
| Address | GPIOA: `0x48000004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOA->OTYPER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[GPIOA_OTYPER.OT15|OT15]] | read-write | Port x configuration bits (y = 0..15) |
| [14] | [[GPIOA_OTYPER.OT14|OT14]] | read-write | Port x configuration bits (y = 0..15) |
| [13] | [[GPIOA_OTYPER.OT13|OT13]] | read-write | Port x configuration bits (y = 0..15) |
| [12] | [[GPIOA_OTYPER.OT12|OT12]] | read-write | Port x configuration bits (y = 0..15) |
| [11] | [[GPIOA_OTYPER.OT11|OT11]] | read-write | Port x configuration bits (y = 0..15) |
| [10] | [[GPIOA_OTYPER.OT10|OT10]] | read-write | Port x configuration bits (y = 0..15) |
| [9] | [[GPIOA_OTYPER.OT9|OT9]] | read-write | Port x configuration bits (y = 0..15) |
| [8] | [[GPIOA_OTYPER.OT8|OT8]] | read-write | Port x configuration bits (y = 0..15) |
| [7] | [[GPIOA_OTYPER.OT7|OT7]] | read-write | Port x configuration bits (y = 0..15) |
| [6] | [[GPIOA_OTYPER.OT6|OT6]] | read-write | Port x configuration bits (y = 0..15) |
| [5] | [[GPIOA_OTYPER.OT5|OT5]] | read-write | Port x configuration bits (y = 0..15) |
| [4] | [[GPIOA_OTYPER.OT4|OT4]] | read-write | Port x configuration bits (y = 0..15) |
| [3] | [[GPIOA_OTYPER.OT3|OT3]] | read-write | Port x configuration bits (y = 0..15) |
| [2] | [[GPIOA_OTYPER.OT2|OT2]] | read-write | Port x configuration bits (y = 0..15) |
| [1] | [[GPIOA_OTYPER.OT1|OT1]] | read-write | Port x configuration bits (y = 0..15) |
| [0] | [[GPIOA_OTYPER.OT0|OT0]] | read-write | Port x configuration bits (y = 0..15) |

## Driver functions that use it
[[LL_GPIO_GetPinOutputType]], [[LL_GPIO_SetPinOutputType]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
