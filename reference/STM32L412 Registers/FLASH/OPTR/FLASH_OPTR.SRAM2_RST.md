---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: a6c18a55a0f5
---
# FLASH_OPTR.SRAM2_RST

**SRAM2 Erase when system reset**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[25]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_SRAM2_RST`, `FLASH_OPTR_SRAM2_RST_Msk`, `FLASH_OPTR_SRAM2_RST_Pos` |

## In C
```c
FLASH->OPTR |= FLASH_OPTR_SRAM2_RST;    // set
FLASH->OPTR &= ~FLASH_OPTR_SRAM2_RST;   // clear
if (FLASH->OPTR & FLASH_OPTR_SRAM2_RST) { }  // test
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
