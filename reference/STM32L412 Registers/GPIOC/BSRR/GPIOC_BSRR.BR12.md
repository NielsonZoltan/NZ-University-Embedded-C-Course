---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 9514c3828865
---
# GPIOC_BSRR.BR12

**Port x reset bit y (y = 0..15)**

| | |
|---|---|
| Register | [[GPIOC_BSRR]] |
| Bits | `[28]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_BSRR_BR12`, `GPIO_BSRR_BR12_Msk`, `GPIO_BSRR_BR12_Pos` |

## In C
```c
GPIOC->BSRR |= GPIO_BSRR_BR12;    // set
GPIOC->BSRR &= ~GPIO_BSRR_BR12;   // clear
if (GPIOC->BSRR & GPIO_BSRR_BR12) { }  // test
```

## Related
- [[GPIOC_BSRR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
