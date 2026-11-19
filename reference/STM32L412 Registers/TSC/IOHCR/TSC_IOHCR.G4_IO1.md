---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: fb960ab8e0c8
---
# TSC_IOHCR.G4_IO1

**G4_IO1**

| | |
|---|---|
| Register | [[TSC_IOHCR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `TSC_IOHCR_G4_IO1`, `TSC_IOHCR_G4_IO1_Msk`, `TSC_IOHCR_G4_IO1_Pos` |

## In C
```c
TSC->IOHCR |= TSC_IOHCR_G4_IO1;    // set
TSC->IOHCR &= ~TSC_IOHCR_G4_IO1;   // clear
if (TSC->IOHCR & TSC_IOHCR_G4_IO1) { }  // test
```

## Related
- [[TSC_IOHCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
