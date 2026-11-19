---
tags: [reference, bitfield, stm32l412, gpio]
status: stub
gen: 0dfd8e41467e
---
# GPIOA_BSRR.BS3

**Port x set bit y (y= 0..15)**

| | |
|---|---|
| Register | [[GPIOA_BSRR]] |
| Bits | `[3]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `GPIO_BSRR_BS3`, `GPIO_BSRR_BS3_Msk`, `GPIO_BSRR_BS3_Pos` |

## In C
```c
GPIOA->BSRR |= GPIO_BSRR_BS3;    // set
GPIOA->BSRR &= ~GPIO_BSRR_BS3;   // clear
if (GPIOA->BSRR & GPIO_BSRR_BS3) { }  // test
```

## Related
- [[GPIOA_BSRR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
