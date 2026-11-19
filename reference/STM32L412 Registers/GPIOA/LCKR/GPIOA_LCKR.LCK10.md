---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: ebb29ec6e83c
---
# GPIOA_LCKR.LCK10

**Port x lock bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOA_LCKR]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_LCKR_LCK10`, `GPIO_LCKR_LCK10_Msk`, `GPIO_LCKR_LCK10_Pos` |

## In C
```c
GPIOA->LCKR |= GPIO_LCKR_LCK10;    // set
GPIOA->LCKR &= ~GPIO_LCKR_LCK10;   // clear
if (GPIOA->LCKR & GPIO_LCKR_LCK10) { }  // test
```

## Related
- [[GPIOA_LCKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
