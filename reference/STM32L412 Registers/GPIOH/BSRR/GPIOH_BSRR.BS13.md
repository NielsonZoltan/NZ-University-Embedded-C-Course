---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 92f7af9f9afc
---
# GPIOH_BSRR.BS13

**Port x set bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOH_BSRR]] |
| Bits | `[13]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_BSRR_BS13`, `GPIO_BSRR_BS13_Msk`, `GPIO_BSRR_BS13_Pos` |

## In C
```c
GPIOH->BSRR |= GPIO_BSRR_BS13;    // set
GPIOH->BSRR &= ~GPIO_BSRR_BS13;   // clear
if (GPIOH->BSRR & GPIO_BSRR_BS13) { }  // test
```

## Related
- [[GPIOH_BSRR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
