---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 2f927f2e2ae0
---
# FLASH_CR.PG

**Programming**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_PG`, `FLASH_CR_PG_Msk`, `FLASH_CR_PG_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_PG;    // set
FLASH->CR &= ~FLASH_CR_PG;   // clear
if (FLASH->CR & FLASH_CR_PG) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
