---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 810726626d92
---
# TSC_IOASCR.G4_IO1

**G4_IO1**

| | |
|---|---|
| Register | [[TSC_IOASCR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOASCR_G4_IO1`, `TSC_IOASCR_G4_IO1_Msk`, `TSC_IOASCR_G4_IO1_Pos` |

## In C
```c
TSC->IOASCR |= TSC_IOASCR_G4_IO1;    // set
TSC->IOASCR &= ~TSC_IOASCR_G4_IO1;   // clear
if (TSC->IOASCR & TSC_IOASCR_G4_IO1) { }  // test
```

## Related
- [[TSC_IOASCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
