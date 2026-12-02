---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: aa4a03bf550c
---
# GPIOA_MODER

**GPIO port mode register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x000` |
| Address | GPIOA: `0x48000000` |
| Reset value | `0xABFFFFFF` |
| Access | read-write |
| In C (CMSIS) | `GPIOA->MODER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:30] | [[GPIOA_MODER.MODER15|MODER15]] | read-write | Port x configuration bits (y = 0..15) |
| [29:28] | [[GPIOA_MODER.MODER14|MODER14]] | read-write | Port x configuration bits (y = 0..15) |
| [27:26] | [[GPIOA_MODER.MODER13|MODER13]] | read-write | Port x configuration bits (y = 0..15) |
| [25:24] | [[GPIOA_MODER.MODER12|MODER12]] | read-write | Port x configuration bits (y = 0..15) |
| [23:22] | [[GPIOA_MODER.MODER11|MODER11]] | read-write | Port x configuration bits (y = 0..15) |
| [21:20] | [[GPIOA_MODER.MODER10|MODER10]] | read-write | Port x configuration bits (y = 0..15) |
| [19:18] | [[GPIOA_MODER.MODER9|MODER9]] | read-write | Port x configuration bits (y = 0..15) |
| [17:16] | [[GPIOA_MODER.MODER8|MODER8]] | read-write | Port x configuration bits (y = 0..15) |
| [15:14] | [[GPIOA_MODER.MODER7|MODER7]] | read-write | Port x configuration bits (y = 0..15) |
| [13:12] | [[GPIOA_MODER.MODER6|MODER6]] | read-write | Port x configuration bits (y = 0..15) |
| [11:10] | [[GPIOA_MODER.MODER5|MODER5]] | read-write | Port x configuration bits (y = 0..15) |
| [9:8] | [[GPIOA_MODER.MODER4|MODER4]] | read-write | Port x configuration bits (y = 0..15) |
| [7:6] | [[GPIOA_MODER.MODER3|MODER3]] | read-write | Port x configuration bits (y = 0..15) |
| [5:4] | [[GPIOA_MODER.MODER2|MODER2]] | read-write | Port x configuration bits (y = 0..15) |
| [3:2] | [[GPIOA_MODER.MODER1|MODER1]] | read-write | Port x configuration bits (y = 0..15) |
| [1:0] | [[GPIOA_MODER.MODER0|MODER0]] | read-write | Port x configuration bits (y = 0..15) |

## Driver functions that use it
[[LL_GPIO_GetPinMode]], [[LL_GPIO_SetPinMode]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
