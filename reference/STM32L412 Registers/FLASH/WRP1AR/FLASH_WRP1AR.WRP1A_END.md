---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 6be7bb209704
---
# FLASH_WRP1AR.WRP1A_END

**WRP first area A end offset**

| | |
|---|---|
| Register | [[FLASH_WRP1AR]] |
| Bits | `[23:16]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_WRP1AR_WRP1A_END`, `FLASH_WRP1AR_WRP1A_END_Msk`, `FLASH_WRP1AR_WRP1A_END_Pos` |

## In C
```c
uint32_t v = (FLASH->WRP1AR & FLASH_WRP1AR_WRP1A_END_Msk) >> FLASH_WRP1AR_WRP1A_END_Pos;  // read
FLASH->WRP1AR = (FLASH->WRP1AR & ~FLASH_WRP1AR_WRP1A_END_Msk) | (new_value << FLASH_WRP1AR_WRP1A_END_Pos);  // write
```

## Related
- [[FLASH_WRP1AR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
