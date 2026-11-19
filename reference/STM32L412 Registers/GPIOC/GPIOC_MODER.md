---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 2a299c1e0c00
---
# GPIOC_MODER

**GPIO port mode register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x000` |
| Address | GPIOC: `0x48000800`, GPIOD: `0x48000C00` |
| Reset value | `0xFFFFFFFF` |
| Access | read-write |
| In C (CMSIS) | `GPIOC->MODER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:30] | [[GPIOC_MODER.MODER15|MODER15]] | read-write | Port x configuration bits (y = 0..15) |
| [29:28] | [[GPIOC_MODER.MODER14|MODER14]] | read-write | Port x configuration bits (y = 0..15) |
| [27:26] | [[GPIOC_MODER.MODER13|MODER13]] | read-write | Port x configuration bits (y = 0..15) |
| [25:24] | [[GPIOC_MODER.MODER12|MODER12]] | read-write | Port x configuration bits (y = 0..15) |
| [23:22] | [[GPIOC_MODER.MODER11|MODER11]] | read-write | Port x configuration bits (y = 0..15) |
| [21:20] | [[GPIOC_MODER.MODER10|MODER10]] | read-write | Port x configuration bits (y = 0..15) |
| [19:18] | [[GPIOC_MODER.MODER9|MODER9]] | read-write | Port x configuration bits (y = 0..15) |
| [17:16] | [[GPIOC_MODER.MODER8|MODER8]] | read-write | Port x configuration bits (y = 0..15) |
| [15:14] | [[GPIOC_MODER.MODER7|MODER7]] | read-write | Port x configuration bits (y = 0..15) |
| [13:12] | [[GPIOC_MODER.MODER6|MODER6]] | read-write | Port x configuration bits (y = 0..15) |
| [11:10] | [[GPIOC_MODER.MODER5|MODER5]] | read-write | Port x configuration bits (y = 0..15) |
| [9:8] | [[GPIOC_MODER.MODER4|MODER4]] | read-write | Port x configuration bits (y = 0..15) |
| [7:6] | [[GPIOC_MODER.MODER3|MODER3]] | read-write | Port x configuration bits (y = 0..15) |
| [5:4] | [[GPIOC_MODER.MODER2|MODER2]] | read-write | Port x configuration bits (y = 0..15) |
| [3:2] | [[GPIOC_MODER.MODER1|MODER1]] | read-write | Port x configuration bits (y = 0..15) |
| [1:0] | [[GPIOC_MODER.MODER0|MODER0]] | read-write | Port x configuration bits (y = 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
