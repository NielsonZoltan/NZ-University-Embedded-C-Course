---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: e53c9c1068e5
---
# FLASH_OPTR.nRST_SHDW

**nRST_SHDW**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_nRST_SHDW`, `FLASH_OPTR_nRST_SHDW_Msk`, `FLASH_OPTR_nRST_SHDW_Pos` |

## In C
```c
FLASH->OPTR |= FLASH_OPTR_nRST_SHDW;    // set
FLASH->OPTR &= ~FLASH_OPTR_nRST_SHDW;   // clear
if (FLASH->OPTR & FLASH_OPTR_nRST_SHDW) { }  // test
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
