---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 592696ec8bb4
---
# TSC_IOCCR.G3_IO4

**G3_IO4**

| | |
|---|---|
| Register | [[TSC_IOCCR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOCCR_G3_IO4`, `TSC_IOCCR_G3_IO4_Msk`, `TSC_IOCCR_G3_IO4_Pos` |

## In C
```c
TSC->IOCCR |= TSC_IOCCR_G3_IO4;    // set
TSC->IOCCR &= ~TSC_IOCCR_G3_IO4;   // clear
if (TSC->IOCCR & TSC_IOCCR_G3_IO4) { }  // test
```

## Related
- [[TSC_IOCCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
