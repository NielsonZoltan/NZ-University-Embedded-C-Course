---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: dc66b366d73c
---
# TSC_IOSCR.G4_IO1

**G4_IO1**

| | |
|---|---|
| Register | [[TSC_IOSCR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOSCR_G4_IO1`, `TSC_IOSCR_G4_IO1_Msk`, `TSC_IOSCR_G4_IO1_Pos` |

## In C
```c
TSC->IOSCR |= TSC_IOSCR_G4_IO1;    // set
TSC->IOSCR &= ~TSC_IOSCR_G4_IO1;   // clear
if (TSC->IOSCR & TSC_IOSCR_G4_IO1) { }  // test
```

## Related
- [[TSC_IOSCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
