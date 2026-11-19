---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: df48bef08990
---
# GPIOH_LCKR.LCK1

**Port x lock bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOH_LCKR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_LCKR_LCK1`, `GPIO_LCKR_LCK1_Msk`, `GPIO_LCKR_LCK1_Pos` |

## In C
```c
GPIOH->LCKR |= GPIO_LCKR_LCK1;    // set
GPIOH->LCKR &= ~GPIO_LCKR_LCK1;   // clear
if (GPIOH->LCKR & GPIO_LCKR_LCK1) { }  // test
```

## Related
- [[GPIOH_LCKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
