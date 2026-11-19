---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: a10730a1c37e
---
# GPIOC_LCKR.LCK15

**Port x lock bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOC_LCKR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_LCKR_LCK15`, `GPIO_LCKR_LCK15_Msk`, `GPIO_LCKR_LCK15_Pos` |

## In C
```c
GPIOC->LCKR |= GPIO_LCKR_LCK15;    // set
GPIOC->LCKR &= ~GPIO_LCKR_LCK15;   // clear
if (GPIOC->LCKR & GPIO_LCKR_LCK15) { }  // test
```

## Related
- [[GPIOC_LCKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
