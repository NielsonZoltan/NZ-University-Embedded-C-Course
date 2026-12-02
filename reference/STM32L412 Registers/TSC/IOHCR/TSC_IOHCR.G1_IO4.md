---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: ee742ebc44a8
---
# TSC_IOHCR.G1_IO4

**G1_IO4**

| | |
|---|---|
| Register | [[TSC_IOHCR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `TSC_IOHCR_G1_IO4`, `TSC_IOHCR_G1_IO4_Msk`, `TSC_IOHCR_G1_IO4_Pos` |

## In C
```c
TSC->IOHCR |= TSC_IOHCR_G1_IO4;    // set
TSC->IOHCR &= ~TSC_IOHCR_G1_IO4;   // clear
if (TSC->IOHCR & TSC_IOHCR_G1_IO4) { }  // test
```

## Related
- [[TSC_IOHCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
