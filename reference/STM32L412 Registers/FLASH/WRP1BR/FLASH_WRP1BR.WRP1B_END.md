---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: aaee983c65e9
---
# FLASH_WRP1BR.WRP1B_END

**Bank 1 WRP second area B end offset**

| | |
|---|---|
| Register | [[FLASH_WRP1BR]] |
| Bits | `[23:16]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_WRP1BR_WRP1B_END`, `FLASH_WRP1BR_WRP1B_END_Msk`, `FLASH_WRP1BR_WRP1B_END_Pos` |

## In C
```c
uint32_t v = (FLASH->WRP1BR & FLASH_WRP1BR_WRP1B_END_Msk) >> FLASH_WRP1BR_WRP1B_END_Pos;  // read
FLASH->WRP1BR = (FLASH->WRP1BR & ~FLASH_WRP1BR_WRP1B_END_Msk) | (new_value << FLASH_WRP1BR_WRP1B_END_Pos);  // write
```

## Related
- [[FLASH_WRP1BR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
