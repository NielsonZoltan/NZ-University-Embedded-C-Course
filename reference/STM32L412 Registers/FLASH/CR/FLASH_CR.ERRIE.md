---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: c1ce94d41142
---
# FLASH_CR.ERRIE

**Error interrupt enable**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[25]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_ERRIE`, `FLASH_CR_ERRIE_Msk`, `FLASH_CR_ERRIE_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_ERRIE;    // set
FLASH->CR &= ~FLASH_CR_ERRIE;   // clear
if (FLASH->CR & FLASH_CR_ERRIE) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
