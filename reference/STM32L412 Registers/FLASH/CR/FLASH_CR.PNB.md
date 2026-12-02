---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 1745d27d8f71
---
# FLASH_CR.PNB

**Page number**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[10:3]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_PNB`, `FLASH_CR_PNB_Msk`, `FLASH_CR_PNB_Pos` |

## In C
```c
uint32_t v = (FLASH->CR & FLASH_CR_PNB_Msk) >> FLASH_CR_PNB_Pos;  // read
FLASH->CR = (FLASH->CR & ~FLASH_CR_PNB_Msk) | (new_value << FLASH_CR_PNB_Pos);  // write
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
