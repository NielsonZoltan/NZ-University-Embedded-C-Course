---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 7e78174f0530
---
# FLASH_CR.OPTLOCK

**Options Lock**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `FLASH_CR_OPTLOCK`, `FLASH_CR_OPTLOCK_Msk`, `FLASH_CR_OPTLOCK_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_OPTLOCK;    // set
FLASH->CR &= ~FLASH_CR_OPTLOCK;   // clear
if (FLASH->CR & FLASH_CR_OPTLOCK) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
