---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: b7052b3b141d
---
# GPIOC_OSPEEDR

**GPIO port output speed register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x008` |
| Address | GPIOC: `0x48000808`, GPIOD: `0x48000C08` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOC->OSPEEDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:30] | [[GPIOC_OSPEEDR.OSPEEDR15|OSPEEDR15]] | read-write | Port x configuration bits (y = 0..15) |
| [29:28] | [[GPIOC_OSPEEDR.OSPEEDR14|OSPEEDR14]] | read-write | Port x configuration bits (y = 0..15) |
| [27:26] | [[GPIOC_OSPEEDR.OSPEEDR13|OSPEEDR13]] | read-write | Port x configuration bits (y = 0..15) |
| [25:24] | [[GPIOC_OSPEEDR.OSPEEDR12|OSPEEDR12]] | read-write | Port x configuration bits (y = 0..15) |
| [23:22] | [[GPIOC_OSPEEDR.OSPEEDR11|OSPEEDR11]] | read-write | Port x configuration bits (y = 0..15) |
| [21:20] | [[GPIOC_OSPEEDR.OSPEEDR10|OSPEEDR10]] | read-write | Port x configuration bits (y = 0..15) |
| [19:18] | [[GPIOC_OSPEEDR.OSPEEDR9|OSPEEDR9]] | read-write | Port x configuration bits (y = 0..15) |
| [17:16] | [[GPIOC_OSPEEDR.OSPEEDR8|OSPEEDR8]] | read-write | Port x configuration bits (y = 0..15) |
| [15:14] | [[GPIOC_OSPEEDR.OSPEEDR7|OSPEEDR7]] | read-write | Port x configuration bits (y = 0..15) |
| [13:12] | [[GPIOC_OSPEEDR.OSPEEDR6|OSPEEDR6]] | read-write | Port x configuration bits (y = 0..15) |
| [11:10] | [[GPIOC_OSPEEDR.OSPEEDR5|OSPEEDR5]] | read-write | Port x configuration bits (y = 0..15) |
| [9:8] | [[GPIOC_OSPEEDR.OSPEEDR4|OSPEEDR4]] | read-write | Port x configuration bits (y = 0..15) |
| [7:6] | [[GPIOC_OSPEEDR.OSPEEDR3|OSPEEDR3]] | read-write | Port x configuration bits (y = 0..15) |
| [5:4] | [[GPIOC_OSPEEDR.OSPEEDR2|OSPEEDR2]] | read-write | Port x configuration bits (y = 0..15) |
| [3:2] | [[GPIOC_OSPEEDR.OSPEEDR1|OSPEEDR1]] | read-write | Port x configuration bits (y = 0..15) |
| [1:0] | [[GPIOC_OSPEEDR.OSPEEDR0|OSPEEDR0]] | read-write | Port x configuration bits (y = 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
