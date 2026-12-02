---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: ff2298a798af
---
# GPIOH_PUPDR

**GPIO port pull-up/pull-down register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOH|GPIOH]] |
| Offset | `0x00C` |
| Address | GPIOH: `0x48001C0C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOH->PUPDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:30] | [[GPIOH_PUPDR.PUPDR15|PUPDR15]] | read-write | Port x configuration bits (y = 0..15) |
| [29:28] | [[GPIOH_PUPDR.PUPDR14|PUPDR14]] | read-write | Port x configuration bits (y = 0..15) |
| [27:26] | [[GPIOH_PUPDR.PUPDR13|PUPDR13]] | read-write | Port x configuration bits (y = 0..15) |
| [25:24] | [[GPIOH_PUPDR.PUPDR12|PUPDR12]] | read-write | Port x configuration bits (y = 0..15) |
| [23:22] | [[GPIOH_PUPDR.PUPDR11|PUPDR11]] | read-write | Port x configuration bits (y = 0..15) |
| [21:20] | [[GPIOH_PUPDR.PUPDR10|PUPDR10]] | read-write | Port x configuration bits (y = 0..15) |
| [19:18] | [[GPIOH_PUPDR.PUPDR9|PUPDR9]] | read-write | Port x configuration bits (y = 0..15) |
| [17:16] | [[GPIOH_PUPDR.PUPDR8|PUPDR8]] | read-write | Port x configuration bits (y = 0..15) |
| [15:14] | [[GPIOH_PUPDR.PUPDR7|PUPDR7]] | read-write | Port x configuration bits (y = 0..15) |
| [13:12] | [[GPIOH_PUPDR.PUPDR6|PUPDR6]] | read-write | Port x configuration bits (y = 0..15) |
| [11:10] | [[GPIOH_PUPDR.PUPDR5|PUPDR5]] | read-write | Port x configuration bits (y = 0..15) |
| [9:8] | [[GPIOH_PUPDR.PUPDR4|PUPDR4]] | read-write | Port x configuration bits (y = 0..15) |
| [7:6] | [[GPIOH_PUPDR.PUPDR3|PUPDR3]] | read-write | Port x configuration bits (y = 0..15) |
| [5:4] | [[GPIOH_PUPDR.PUPDR2|PUPDR2]] | read-write | Port x configuration bits (y = 0..15) |
| [3:2] | [[GPIOH_PUPDR.PUPDR1|PUPDR1]] | read-write | Port x configuration bits (y = 0..15) |
| [1:0] | [[GPIOH_PUPDR.PUPDR0|PUPDR0]] | read-write | Port x configuration bits (y = 0..15) |

## Related
- [[STM32L412 GPIOH]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
