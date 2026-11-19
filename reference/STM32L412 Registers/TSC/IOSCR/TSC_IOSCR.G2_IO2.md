---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 15a3233c9289
---
# TSC_IOSCR.G2_IO2

**G2_IO2**

| | |
|---|---|
| Register | [[TSC_IOSCR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOSCR_G2_IO2`, `TSC_IOSCR_G2_IO2_Msk`, `TSC_IOSCR_G2_IO2_Pos` |

## In C
```c
TSC->IOSCR |= TSC_IOSCR_G2_IO2;    // set
TSC->IOSCR &= ~TSC_IOSCR_G2_IO2;   // clear
if (TSC->IOSCR & TSC_IOSCR_G2_IO2) { }  // test
```

## Related
- [[TSC_IOSCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
