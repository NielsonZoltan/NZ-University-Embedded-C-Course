---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 8c0abab7f6e2
---
# TSC_IOHCR.G4_IO3

**G4_IO3**

| | |
|---|---|
| Register | [[TSC_IOHCR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `TSC_IOHCR_G4_IO3`, `TSC_IOHCR_G4_IO3_Msk`, `TSC_IOHCR_G4_IO3_Pos` |

## In C
```c
TSC->IOHCR |= TSC_IOHCR_G4_IO3;    // set
TSC->IOHCR &= ~TSC_IOHCR_G4_IO3;   // clear
if (TSC->IOHCR & TSC_IOHCR_G4_IO3) { }  // test
```

## Related
- [[TSC_IOHCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
