---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: ea289eab9a99
---
# FLASH_ECCR.SYSF_ECC

**System Flash ECC fail**

| | |
|---|---|
| Register | [[FLASH_ECCR]] |
| Bits | `[20]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ECCR_SYSF_ECC`, `FLASH_ECCR_SYSF_ECC_Msk`, `FLASH_ECCR_SYSF_ECC_Pos` |

## In C
```c
FLASH->ECCR |= FLASH_ECCR_SYSF_ECC;    // set
FLASH->ECCR &= ~FLASH_ECCR_SYSF_ECC;   // clear
if (FLASH->ECCR & FLASH_ECCR_SYSF_ECC) { }  // test
```

## Related
- [[FLASH_ECCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
