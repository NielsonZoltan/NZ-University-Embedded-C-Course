---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 5be050db5a82
---
# FLASH_PCROP1ER.PCROP1_END

**Bank 1 PCROP area end offset**

| | |
|---|---|
| Register | [[FLASH_PCROP1ER]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_PCROP1ER_PCROP1_END`, `FLASH_PCROP1ER_PCROP1_END_Msk`, `FLASH_PCROP1ER_PCROP1_END_Pos` |

## In C
```c
uint32_t v = (FLASH->PCROP1ER & FLASH_PCROP1ER_PCROP1_END_Msk) >> FLASH_PCROP1ER_PCROP1_END_Pos;  // read
FLASH->PCROP1ER = (FLASH->PCROP1ER & ~FLASH_PCROP1ER_PCROP1_END_Msk) | (new_value << FLASH_PCROP1ER_PCROP1_END_Pos);  // write
```

## Related
- [[FLASH_PCROP1ER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
