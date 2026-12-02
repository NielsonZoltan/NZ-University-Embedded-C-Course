---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 9b4134bee342
---
# FLASH_ECCR.ECCIE

**ECC correction interrupt enable**

| | |
|---|---|
| Register | [[FLASH_ECCR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ECCR_ECCIE`, `FLASH_ECCR_ECCIE_Msk`, `FLASH_ECCR_ECCIE_Pos` |

## In C
```c
FLASH->ECCR |= FLASH_ECCR_ECCIE;    // set
FLASH->ECCR &= ~FLASH_ECCR_ECCIE;   // clear
if (FLASH->ECCR & FLASH_ECCR_ECCIE) { }  // test
```

## Related
- [[FLASH_ECCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
