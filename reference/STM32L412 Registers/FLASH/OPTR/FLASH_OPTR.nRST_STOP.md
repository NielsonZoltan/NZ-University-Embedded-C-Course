---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 032be578f4be
---
# FLASH_OPTR.nRST_STOP

**nRST_STOP**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_nRST_STOP`, `FLASH_OPTR_nRST_STOP_Msk`, `FLASH_OPTR_nRST_STOP_Pos` |

## In C
```c
FLASH->OPTR |= FLASH_OPTR_nRST_STOP;    // set
FLASH->OPTR &= ~FLASH_OPTR_nRST_STOP;   // clear
if (FLASH->OPTR & FLASH_OPTR_nRST_STOP) { }  // test
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
