---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 78aec9b794ec
---
# GPIOB_BSRR.BS11

**Port x set bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOB_BSRR]] |
| Bits | `[11]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_BSRR_BS11`, `GPIO_BSRR_BS11_Msk`, `GPIO_BSRR_BS11_Pos` |

## In C
```c
GPIOB->BSRR |= GPIO_BSRR_BS11;    // set
GPIOB->BSRR &= ~GPIO_BSRR_BS11;   // clear
if (GPIOB->BSRR & GPIO_BSRR_BS11) { }  // test
```

## Related
- [[GPIOB_BSRR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
