---
tags: [reference, register, stm32l412, gpio]
status: stub
gen: 330fd2f65f7c
---
# GPIOA_LCKR

**GPIO port configuration lock register**

| | |
|---|---|
| Peripheral | [[STM32L412 GPIOA|GPIOA]] |
| Offset | `0x01C` |
| Address | GPIOA: `0x4800001C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `GPIOA->LCKR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[GPIOA_LCKR.LCKK|LCKK]] | read-write | Port x lock bit y (y= 0..15) |
| [15] | [[GPIOA_LCKR.LCK15|LCK15]] | read-write | Port x lock bit y (y= 0..15) |
| [14] | [[GPIOA_LCKR.LCK14|LCK14]] | read-write | Port x lock bit y (y= 0..15) |
| [13] | [[GPIOA_LCKR.LCK13|LCK13]] | read-write | Port x lock bit y (y= 0..15) |
| [12] | [[GPIOA_LCKR.LCK12|LCK12]] | read-write | Port x lock bit y (y= 0..15) |
| [11] | [[GPIOA_LCKR.LCK11|LCK11]] | read-write | Port x lock bit y (y= 0..15) |
| [10] | [[GPIOA_LCKR.LCK10|LCK10]] | read-write | Port x lock bit y (y= 0..15) |
| [9] | [[GPIOA_LCKR.LCK9|LCK9]] | read-write | Port x lock bit y (y= 0..15) |
| [8] | [[GPIOA_LCKR.LCK8|LCK8]] | read-write | Port x lock bit y (y= 0..15) |
| [7] | [[GPIOA_LCKR.LCK7|LCK7]] | read-write | Port x lock bit y (y= 0..15) |
| [6] | [[GPIOA_LCKR.LCK6|LCK6]] | read-write | Port x lock bit y (y= 0..15) |
| [5] | [[GPIOA_LCKR.LCK5|LCK5]] | read-write | Port x lock bit y (y= 0..15) |
| [4] | [[GPIOA_LCKR.LCK4|LCK4]] | read-write | Port x lock bit y (y= 0..15) |
| [3] | [[GPIOA_LCKR.LCK3|LCK3]] | read-write | Port x lock bit y (y= 0..15) |
| [2] | [[GPIOA_LCKR.LCK2|LCK2]] | read-write | Port x lock bit y (y= 0..15) |
| [1] | [[GPIOA_LCKR.LCK1|LCK1]] | read-write | Port x lock bit y (y= 0..15) |
| [0] | [[GPIOA_LCKR.LCK0|LCK0]] | read-write | Port x lock bit y (y= 0..15) |

## Driver functions that use it
[[LL_GPIO_IsAnyPinLocked]], [[LL_GPIO_IsPinLocked]], [[LL_GPIO_LockPin]]

## Related
- [[STM32L412 GPIOA]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
