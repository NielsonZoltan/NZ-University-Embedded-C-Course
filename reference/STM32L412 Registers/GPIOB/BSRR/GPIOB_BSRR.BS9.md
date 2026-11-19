---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: d50e5ae7a055
---
# GPIOB_BSRR.BS9

**Port x set bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOB_BSRR]] |
| Bits | `[9]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_BSRR_BS9`, `GPIO_BSRR_BS9_Msk`, `GPIO_BSRR_BS9_Pos` |

## In C
```c
GPIOB->BSRR |= GPIO_BSRR_BS9;    // set
GPIOB->BSRR &= ~GPIO_BSRR_BS9;   // clear
if (GPIOB->BSRR & GPIO_BSRR_BS9) { }  // test
```

## Related
- [[GPIOB_BSRR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
