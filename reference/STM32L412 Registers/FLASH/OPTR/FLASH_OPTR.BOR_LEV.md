---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 986fabb473af
---
# FLASH_OPTR.BOR_LEV

**BOR reset Level**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[10:8]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_BOR_LEV`, `FLASH_OPTR_BOR_LEV_Msk`, `FLASH_OPTR_BOR_LEV_Pos` |

## In C
```c
uint32_t v = (FLASH->OPTR & FLASH_OPTR_BOR_LEV_Msk) >> FLASH_OPTR_BOR_LEV_Pos;  // read
FLASH->OPTR = (FLASH->OPTR & ~FLASH_OPTR_BOR_LEV_Msk) | (new_value << FLASH_OPTR_BOR_LEV_Pos);  // write
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
