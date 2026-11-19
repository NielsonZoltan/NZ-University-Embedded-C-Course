---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 8a4bc24301c8
---
# FLASH_CR.FSTPG

**Fast programming**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[18]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_FSTPG`, `FLASH_CR_FSTPG_Msk`, `FLASH_CR_FSTPG_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_FSTPG;    // set
FLASH->CR &= ~FLASH_CR_FSTPG;   // clear
if (FLASH->CR & FLASH_CR_FSTPG) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
