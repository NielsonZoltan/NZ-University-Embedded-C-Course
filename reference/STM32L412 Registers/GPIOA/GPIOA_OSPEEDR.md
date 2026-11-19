---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 78ca06b7d196
---
# GPIOA_OSPEEDR

**GPIO port output speed register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x008` |
| Address | GPIOA: `0x48000008` |
| Reset value | `0x0C000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOA->OSPEEDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:30] | [[GPIOA_OSPEEDR.OSPEEDR15|OSPEEDR15]] | read-write | Port x configuration bits (y = 0..15) |
| [29:28] | [[GPIOA_OSPEEDR.OSPEEDR14|OSPEEDR14]] | read-write | Port x configuration bits (y = 0..15) |
| [27:26] | [[GPIOA_OSPEEDR.OSPEEDR13|OSPEEDR13]] | read-write | Port x configuration bits (y = 0..15) |
| [25:24] | [[GPIOA_OSPEEDR.OSPEEDR12|OSPEEDR12]] | read-write | Port x configuration bits (y = 0..15) |
| [23:22] | [[GPIOA_OSPEEDR.OSPEEDR11|OSPEEDR11]] | read-write | Port x configuration bits (y = 0..15) |
| [21:20] | [[GPIOA_OSPEEDR.OSPEEDR10|OSPEEDR10]] | read-write | Port x configuration bits (y = 0..15) |
| [19:18] | [[GPIOA_OSPEEDR.OSPEEDR9|OSPEEDR9]] | read-write | Port x configuration bits (y = 0..15) |
| [17:16] | [[GPIOA_OSPEEDR.OSPEEDR8|OSPEEDR8]] | read-write | Port x configuration bits (y = 0..15) |
| [15:14] | [[GPIOA_OSPEEDR.OSPEEDR7|OSPEEDR7]] | read-write | Port x configuration bits (y = 0..15) |
| [13:12] | [[GPIOA_OSPEEDR.OSPEEDR6|OSPEEDR6]] | read-write | Port x configuration bits (y = 0..15) |
| [11:10] | [[GPIOA_OSPEEDR.OSPEEDR5|OSPEEDR5]] | read-write | Port x configuration bits (y = 0..15) |
| [9:8] | [[GPIOA_OSPEEDR.OSPEEDR4|OSPEEDR4]] | read-write | Port x configuration bits (y = 0..15) |
| [7:6] | [[GPIOA_OSPEEDR.OSPEEDR3|OSPEEDR3]] | read-write | Port x configuration bits (y = 0..15) |
| [5:4] | [[GPIOA_OSPEEDR.OSPEEDR2|OSPEEDR2]] | read-write | Port x configuration bits (y = 0..15) |
| [3:2] | [[GPIOA_OSPEEDR.OSPEEDR1|OSPEEDR1]] | read-write | Port x configuration bits (y = 0..15) |
| [1:0] | [[GPIOA_OSPEEDR.OSPEEDR0|OSPEEDR0]] | read-write | Port x configuration bits (y = 0..15) |

## Driver functions that use it
[[LL_GPIO_GetPinSpeed]], [[LL_GPIO_SetPinSpeed]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
