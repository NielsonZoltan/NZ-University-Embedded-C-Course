---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 2603e402462a
---
# TSC_IOASCR.G4_IO4

**G4_IO4**

| | |
|---|---|
| Register | [[TSC_IOASCR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOASCR_G4_IO4`, `TSC_IOASCR_G4_IO4_Msk`, `TSC_IOASCR_G4_IO4_Pos` |

## In C
```c
TSC->IOASCR |= TSC_IOASCR_G4_IO4;    // set
TSC->IOASCR &= ~TSC_IOASCR_G4_IO4;   // clear
if (TSC->IOASCR & TSC_IOASCR_G4_IO4) { }  // test
```

## Related
- [[TSC_IOASCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
