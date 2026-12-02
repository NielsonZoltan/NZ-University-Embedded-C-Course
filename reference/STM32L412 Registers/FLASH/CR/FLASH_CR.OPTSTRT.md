---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: ff57ba00ef3b
---
# FLASH_CR.OPTSTRT

**Options modification start**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_OPTSTRT`, `FLASH_CR_OPTSTRT_Msk`, `FLASH_CR_OPTSTRT_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_OPTSTRT;    // set
FLASH->CR &= ~FLASH_CR_OPTSTRT;   // clear
if (FLASH->CR & FLASH_CR_OPTSTRT) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
