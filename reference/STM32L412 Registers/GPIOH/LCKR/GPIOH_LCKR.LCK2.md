---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 7c370c2f46e4
---
# GPIOH_LCKR.LCK2

**Port x lock bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOH_LCKR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_LCKR_LCK2`, `GPIO_LCKR_LCK2_Msk`, `GPIO_LCKR_LCK2_Pos` |

## In C
```c
GPIOH->LCKR |= GPIO_LCKR_LCK2;    // set
GPIOH->LCKR &= ~GPIO_LCKR_LCK2;   // clear
if (GPIOH->LCKR & GPIO_LCKR_LCK2) { }  // test
```

## Related
- [[GPIOH_LCKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
