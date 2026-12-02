---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 5d5de260df49
---
# FLASH_CR.PER

**Page erase**

| | |
|---|---|
| Register | [[FLASH_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_CR_PER`, `FLASH_CR_PER_Msk`, `FLASH_CR_PER_Pos` |

## In C
```c
FLASH->CR |= FLASH_CR_PER;    // set
FLASH->CR &= ~FLASH_CR_PER;   // clear
if (FLASH->CR & FLASH_CR_PER) { }  // test
```

## Related
- [[FLASH_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
