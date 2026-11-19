---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: aad2b8aefe07
---
# FLASH_WRP1BR.WRP1B_STRT

**Bank 1 WRP second area B start offset**

| | |
|---|---|
| Register | [[FLASH_WRP1BR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_WRP1BR_WRP1B_STRT`, `FLASH_WRP1BR_WRP1B_STRT_Msk`, `FLASH_WRP1BR_WRP1B_STRT_Pos` |

## In C
```c
uint32_t v = (FLASH->WRP1BR & FLASH_WRP1BR_WRP1B_STRT_Msk) >> FLASH_WRP1BR_WRP1B_STRT_Pos;  // read
FLASH->WRP1BR = (FLASH->WRP1BR & ~FLASH_WRP1BR_WRP1B_STRT_Msk) | (new_value << FLASH_WRP1BR_WRP1B_STRT_Pos);  // write
```

## Related
- [[FLASH_WRP1BR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
