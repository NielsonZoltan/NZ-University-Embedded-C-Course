---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: eab6f5ebc6b6
---
# FLASH_CR.EOPIE

**End of operation interrupt enable**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_EOPIE`, `FLASH_CR_EOPIE_Msk`, `FLASH_CR_EOPIE_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_EOPIE;    // set
FLASH->CR &= ~FLASH_CR_EOPIE;   // clear
if (FLASH->CR & FLASH_CR_EOPIE) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
