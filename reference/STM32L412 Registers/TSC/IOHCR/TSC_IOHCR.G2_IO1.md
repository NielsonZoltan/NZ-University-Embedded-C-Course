---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 6ea51bcf21d9
---
# TSC_IOHCR.G2_IO1

**G2_IO1**

| | |
|---|---|
| Register | [[TSC_IOHCR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `TSC_IOHCR_G2_IO1`, `TSC_IOHCR_G2_IO1_Msk`, `TSC_IOHCR_G2_IO1_Pos` |

## In C
```c
TSC->IOHCR |= TSC_IOHCR_G2_IO1;    // set
TSC->IOHCR &= ~TSC_IOHCR_G2_IO1;   // clear
if (TSC->IOHCR & TSC_IOHCR_G2_IO1) { }  // test
```

## Related
- [[TSC_IOHCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
