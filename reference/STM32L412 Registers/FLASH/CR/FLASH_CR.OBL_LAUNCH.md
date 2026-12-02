---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: d51a32b3d5f6
---
# FLASH_CR.OBL_LAUNCH

**Force the option byte loading**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[27]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_OBL_LAUNCH`, `FLASH_CR_OBL_LAUNCH_Msk`, `FLASH_CR_OBL_LAUNCH_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_OBL_LAUNCH;    // set
FLASH->CR &= ~FLASH_CR_OBL_LAUNCH;   // clear
if (FLASH->CR & FLASH_CR_OBL_LAUNCH) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
