---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: cf6b24e9a866
---
# FLASH_PCROP1SR.PCROP1_STRT

**Bank 1 PCROP area start offset**

| | |
|---|---|
| Register | [[FLASH_PCROP1SR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_PCROP1SR_PCROP1_STRT`, `FLASH_PCROP1SR_PCROP1_STRT_Msk`, `FLASH_PCROP1SR_PCROP1_STRT_Pos` |

## In C
```c
uint32_t v = (FLASH->PCROP1SR & FLASH_PCROP1SR_PCROP1_STRT_Msk) >> FLASH_PCROP1SR_PCROP1_STRT_Pos;  // read
FLASH->PCROP1SR = (FLASH->PCROP1SR & ~FLASH_PCROP1SR_PCROP1_STRT_Msk) | (new_value << FLASH_PCROP1SR_PCROP1_STRT_Pos);  // write
```

## Related
- [[FLASH_PCROP1SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
