---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 91b40739fa02
---
# FLASH_CR.MER1

**Bank 1 Mass erase**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_MER1`, `FLASH_CR_MER1_Msk`, `FLASH_CR_MER1_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_MER1;    // set
FLASH->CR &= ~FLASH_CR_MER1;   // clear
if (FLASH->CR & FLASH_CR_MER1) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
