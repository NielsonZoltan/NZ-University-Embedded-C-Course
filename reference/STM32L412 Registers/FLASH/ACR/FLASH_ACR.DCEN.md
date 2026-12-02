---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: e8b4ca3cf2bb
---
# FLASH_ACR.DCEN

**Data cache enable**

| | |
|---|---|
| Register | [[FLASH_ACR]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `FLASH_ACR_DCEN`, `FLASH_ACR_DCEN_Msk`, `FLASH_ACR_DCEN_Pos` |

## In C
```c
FLASH->ACR |= FLASH_ACR_DCEN;    // set
FLASH->ACR &= ~FLASH_ACR_DCEN;   // clear
if (FLASH->ACR & FLASH_ACR_DCEN) { }  // test
```

## Related
- [[FLASH_ACR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
