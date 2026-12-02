---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 7402c818f3a4
---
# FLASH_OPTR.IWDG_STOP

**Independent watchdog counter freeze in Stop mode**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_IWDG_STOP`, `FLASH_OPTR_IWDG_STOP_Msk`, `FLASH_OPTR_IWDG_STOP_Pos` |

## In C
```c
FLASH->OPTR |= FLASH_OPTR_IWDG_STOP;    // set
FLASH->OPTR &= ~FLASH_OPTR_IWDG_STOP;   // clear
if (FLASH->OPTR & FLASH_OPTR_IWDG_STOP) { }  // test
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
