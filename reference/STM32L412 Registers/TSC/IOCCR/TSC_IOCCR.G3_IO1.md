---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 4fad7f6f21a7
---
# TSC_IOCCR.G3_IO1

**G3_IO1**

| | |
|---|---|
| Register | [[TSC_IOCCR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOCCR_G3_IO1`, `TSC_IOCCR_G3_IO1_Msk`, `TSC_IOCCR_G3_IO1_Pos` |

## In C
```c
TSC->IOCCR |= TSC_IOCCR_G3_IO1;    // set
TSC->IOCCR &= ~TSC_IOCCR_G3_IO1;   // clear
if (TSC->IOCCR & TSC_IOCCR_G3_IO1) { }  // test
```

## Related
- [[TSC_IOCCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
