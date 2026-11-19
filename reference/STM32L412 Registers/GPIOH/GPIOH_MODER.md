---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 036b460c7e90
---
# GPIOH_MODER

**GPIO port mode register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOH|GPIOH]] |
| Offset | `0x000` |
| Address | GPIOH: `0x48001C00` |
| Reset value | `0x0000000F` |
| Access | read-write |
| In C (CMSIS) | `GPIOH->MODER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:30] | [[GPIOH_MODER.MODER15|MODER15]] | read-write | Port x configuration bits (y = 0..15) |
| [29:28] | [[GPIOH_MODER.MODER14|MODER14]] | read-write | Port x configuration bits (y = 0..15) |
| [27:26] | [[GPIOH_MODER.MODER13|MODER13]] | read-write | Port x configuration bits (y = 0..15) |
| [25:24] | [[GPIOH_MODER.MODER12|MODER12]] | read-write | Port x configuration bits (y = 0..15) |
| [23:22] | [[GPIOH_MODER.MODER11|MODER11]] | read-write | Port x configuration bits (y = 0..15) |
| [21:20] | [[GPIOH_MODER.MODER10|MODER10]] | read-write | Port x configuration bits (y = 0..15) |
| [19:18] | [[GPIOH_MODER.MODER9|MODER9]] | read-write | Port x configuration bits (y = 0..15) |
| [17:16] | [[GPIOH_MODER.MODER8|MODER8]] | read-write | Port x configuration bits (y = 0..15) |
| [15:14] | [[GPIOH_MODER.MODER7|MODER7]] | read-write | Port x configuration bits (y = 0..15) |
| [13:12] | [[GPIOH_MODER.MODER6|MODER6]] | read-write | Port x configuration bits (y = 0..15) |
| [11:10] | [[GPIOH_MODER.MODER5|MODER5]] | read-write | Port x configuration bits (y = 0..15) |
| [9:8] | [[GPIOH_MODER.MODER4|MODER4]] | read-write | Port x configuration bits (y = 0..15) |
| [7:6] | [[GPIOH_MODER.MODER3|MODER3]] | read-write | Port x configuration bits (y = 0..15) |
| [5:4] | [[GPIOH_MODER.MODER2|MODER2]] | read-write | Port x configuration bits (y = 0..15) |
| [3:2] | [[GPIOH_MODER.MODER1|MODER1]] | read-write | Port x configuration bits (y = 0..15) |
| [1:0] | [[GPIOH_MODER.MODER0|MODER0]] | read-write | Port x configuration bits (y = 0..15) |

## Related
- [[STM32L412 GPIOH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
