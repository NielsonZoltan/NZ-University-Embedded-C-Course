---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 5c0c0ecfd525
---
# GPIOC_BSRR

**GPIO port bit set/reset register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOC|GPIOC]] |
| Offset | `0x018` |
| Address | GPIOC: `0x48000818`, GPIOD: `0x48000C18` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `GPIOC->BSRR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[GPIOC_BSRR.BR15|BR15]] | write-only | Port x reset bit y (y = 0..15) |
| [30] | [[GPIOC_BSRR.BR14|BR14]] | write-only | Port x reset bit y (y = 0..15) |
| [29] | [[GPIOC_BSRR.BR13|BR13]] | write-only | Port x reset bit y (y = 0..15) |
| [28] | [[GPIOC_BSRR.BR12|BR12]] | write-only | Port x reset bit y (y = 0..15) |
| [27] | [[GPIOC_BSRR.BR11|BR11]] | write-only | Port x reset bit y (y = 0..15) |
| [26] | [[GPIOC_BSRR.BR10|BR10]] | write-only | Port x reset bit y (y = 0..15) |
| [25] | [[GPIOC_BSRR.BR9|BR9]] | write-only | Port x reset bit y (y = 0..15) |
| [24] | [[GPIOC_BSRR.BR8|BR8]] | write-only | Port x reset bit y (y = 0..15) |
| [23] | [[GPIOC_BSRR.BR7|BR7]] | write-only | Port x reset bit y (y = 0..15) |
| [22] | [[GPIOC_BSRR.BR6|BR6]] | write-only | Port x reset bit y (y = 0..15) |
| [21] | [[GPIOC_BSRR.BR5|BR5]] | write-only | Port x reset bit y (y = 0..15) |
| [20] | [[GPIOC_BSRR.BR4|BR4]] | write-only | Port x reset bit y (y = 0..15) |
| [19] | [[GPIOC_BSRR.BR3|BR3]] | write-only | Port x reset bit y (y = 0..15) |
| [18] | [[GPIOC_BSRR.BR2|BR2]] | write-only | Port x reset bit y (y = 0..15) |
| [17] | [[GPIOC_BSRR.BR1|BR1]] | write-only | Port x reset bit y (y = 0..15) |
| [16] | [[GPIOC_BSRR.BR0|BR0]] | write-only | Port x set bit y (y= 0..15) |
| [15] | [[GPIOC_BSRR.BS15|BS15]] | write-only | Port x set bit y (y= 0..15) |
| [14] | [[GPIOC_BSRR.BS14|BS14]] | write-only | Port x set bit y (y= 0..15) |
| [13] | [[GPIOC_BSRR.BS13|BS13]] | write-only | Port x set bit y (y= 0..15) |
| [12] | [[GPIOC_BSRR.BS12|BS12]] | write-only | Port x set bit y (y= 0..15) |
| [11] | [[GPIOC_BSRR.BS11|BS11]] | write-only | Port x set bit y (y= 0..15) |
| [10] | [[GPIOC_BSRR.BS10|BS10]] | write-only | Port x set bit y (y= 0..15) |
| [9] | [[GPIOC_BSRR.BS9|BS9]] | write-only | Port x set bit y (y= 0..15) |
| [8] | [[GPIOC_BSRR.BS8|BS8]] | write-only | Port x set bit y (y= 0..15) |
| [7] | [[GPIOC_BSRR.BS7|BS7]] | write-only | Port x set bit y (y= 0..15) |
| [6] | [[GPIOC_BSRR.BS6|BS6]] | write-only | Port x set bit y (y= 0..15) |
| [5] | [[GPIOC_BSRR.BS5|BS5]] | write-only | Port x set bit y (y= 0..15) |
| [4] | [[GPIOC_BSRR.BS4|BS4]] | write-only | Port x set bit y (y= 0..15) |
| [3] | [[GPIOC_BSRR.BS3|BS3]] | write-only | Port x set bit y (y= 0..15) |
| [2] | [[GPIOC_BSRR.BS2|BS2]] | write-only | Port x set bit y (y= 0..15) |
| [1] | [[GPIOC_BSRR.BS1|BS1]] | write-only | Port x set bit y (y= 0..15) |
| [0] | [[GPIOC_BSRR.BS0|BS0]] | write-only | Port x set bit y (y= 0..15) |

## Related
- [[STM32L412 GPIOC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
