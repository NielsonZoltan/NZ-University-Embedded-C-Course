---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: e1c73f43afc5
---
# FLASH_ECCR.ECCC

**ECC correction**

| | |
|---|---|
| Register | [[FLASH_ECCR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ECCR_ECCC`, `FLASH_ECCR_ECCC_Msk`, `FLASH_ECCR_ECCC_Pos` |

## In C
```c
FLASH->ECCR |= FLASH_ECCR_ECCC;    // set
FLASH->ECCR &= ~FLASH_ECCR_ECCC;   // clear
if (FLASH->ECCR & FLASH_ECCR_ECCC) { }  // test
```

## Related
- [[FLASH_ECCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
