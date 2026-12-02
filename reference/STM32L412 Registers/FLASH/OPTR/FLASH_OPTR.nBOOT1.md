---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 7e4dd8b79bc0
---
# FLASH_OPTR.nBOOT1

**Boot configuration**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_nBOOT1`, `FLASH_OPTR_nBOOT1_Msk`, `FLASH_OPTR_nBOOT1_Pos` |

## In C
```c
FLASH->OPTR |= FLASH_OPTR_nBOOT1;    // set
FLASH->OPTR &= ~FLASH_OPTR_nBOOT1;   // clear
if (FLASH->OPTR & FLASH_OPTR_nBOOT1) { }  // test
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
