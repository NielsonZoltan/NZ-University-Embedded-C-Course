---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 7912308dbe83
---
# GPIOA_BSRR

**GPIO port bit set/reset register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x018` |
| Address | GPIOA: `0x48000018` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `GPIOA->BSRR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[GPIOA_BSRR.BR15|BR15]] | write-only | Port x reset bit y (y = 0..15) |
| [30] | [[GPIOA_BSRR.BR14|BR14]] | write-only | Port x reset bit y (y = 0..15) |
| [29] | [[GPIOA_BSRR.BR13|BR13]] | write-only | Port x reset bit y (y = 0..15) |
| [28] | [[GPIOA_BSRR.BR12|BR12]] | write-only | Port x reset bit y (y = 0..15) |
| [27] | [[GPIOA_BSRR.BR11|BR11]] | write-only | Port x reset bit y (y = 0..15) |
| [26] | [[GPIOA_BSRR.BR10|BR10]] | write-only | Port x reset bit y (y = 0..15) |
| [25] | [[GPIOA_BSRR.BR9|BR9]] | write-only | Port x reset bit y (y = 0..15) |
| [24] | [[GPIOA_BSRR.BR8|BR8]] | write-only | Port x reset bit y (y = 0..15) |
| [23] | [[GPIOA_BSRR.BR7|BR7]] | write-only | Port x reset bit y (y = 0..15) |
| [22] | [[GPIOA_BSRR.BR6|BR6]] | write-only | Port x reset bit y (y = 0..15) |
| [21] | [[GPIOA_BSRR.BR5|BR5]] | write-only | Port x reset bit y (y = 0..15) |
| [20] | [[GPIOA_BSRR.BR4|BR4]] | write-only | Port x reset bit y (y = 0..15) |
| [19] | [[GPIOA_BSRR.BR3|BR3]] | write-only | Port x reset bit y (y = 0..15) |
| [18] | [[GPIOA_BSRR.BR2|BR2]] | write-only | Port x reset bit y (y = 0..15) |
| [17] | [[GPIOA_BSRR.BR1|BR1]] | write-only | Port x reset bit y (y = 0..15) |
| [16] | [[GPIOA_BSRR.BR0|BR0]] | write-only | Port x set bit y (y= 0..15) |
| [15] | [[GPIOA_BSRR.BS15|BS15]] | write-only | Port x set bit y (y= 0..15) |
| [14] | [[GPIOA_BSRR.BS14|BS14]] | write-only | Port x set bit y (y= 0..15) |
| [13] | [[GPIOA_BSRR.BS13|BS13]] | write-only | Port x set bit y (y= 0..15) |
| [12] | [[GPIOA_BSRR.BS12|BS12]] | write-only | Port x set bit y (y= 0..15) |
| [11] | [[GPIOA_BSRR.BS11|BS11]] | write-only | Port x set bit y (y= 0..15) |
| [10] | [[GPIOA_BSRR.BS10|BS10]] | write-only | Port x set bit y (y= 0..15) |
| [9] | [[GPIOA_BSRR.BS9|BS9]] | write-only | Port x set bit y (y= 0..15) |
| [8] | [[GPIOA_BSRR.BS8|BS8]] | write-only | Port x set bit y (y= 0..15) |
| [7] | [[GPIOA_BSRR.BS7|BS7]] | write-only | Port x set bit y (y= 0..15) |
| [6] | [[GPIOA_BSRR.BS6|BS6]] | write-only | Port x set bit y (y= 0..15) |
| [5] | [[GPIOA_BSRR.BS5|BS5]] | write-only | Port x set bit y (y= 0..15) |
| [4] | [[GPIOA_BSRR.BS4|BS4]] | write-only | Port x set bit y (y= 0..15) |
| [3] | [[GPIOA_BSRR.BS3|BS3]] | write-only | Port x set bit y (y= 0..15) |
| [2] | [[GPIOA_BSRR.BS2|BS2]] | write-only | Port x set bit y (y= 0..15) |
| [1] | [[GPIOA_BSRR.BS1|BS1]] | write-only | Port x set bit y (y= 0..15) |
| [0] | [[GPIOA_BSRR.BS0|BS0]] | write-only | Port x set bit y (y= 0..15) |

## Driver functions that use it
[[LL_GPIO_SetOutputPin]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
