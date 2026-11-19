---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: b6fbafc7b696
---
# FLASH_ECCR.ADDR_ECC

**ECC fail address**

| | |
|---|---|
| Register | [[FLASH_ECCR]] |
| Bits | `[18:0]` (19 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ECCR_ADDR_ECC`, `FLASH_ECCR_ADDR_ECC_Msk`, `FLASH_ECCR_ADDR_ECC_Pos` |

## In C
```c
uint32_t v = (FLASH->ECCR & FLASH_ECCR_ADDR_ECC_Msk) >> FLASH_ECCR_ADDR_ECC_Pos;  // read
FLASH->ECCR = (FLASH->ECCR & ~FLASH_ECCR_ADDR_ECC_Msk) | (new_value << FLASH_ECCR_ADDR_ECC_Pos);  // write
```

## Related
- [[FLASH_ECCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
