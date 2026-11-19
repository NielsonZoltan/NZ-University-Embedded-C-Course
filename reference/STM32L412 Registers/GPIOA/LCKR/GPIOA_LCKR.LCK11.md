---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: d015166cefc4
---
# GPIOA_LCKR.LCK11

**Port x lock bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOA_LCKR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_LCKR_LCK11`, `GPIO_LCKR_LCK11_Msk`, `GPIO_LCKR_LCK11_Pos` |

## In C
```c
GPIOA->LCKR |= GPIO_LCKR_LCK11;    // set
GPIOA->LCKR &= ~GPIO_LCKR_LCK11;   // clear
if (GPIOA->LCKR & GPIO_LCKR_LCK11) { }  // test
```

## Related
- [[GPIOA_LCKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
