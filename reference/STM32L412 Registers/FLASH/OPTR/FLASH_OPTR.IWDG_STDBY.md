---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: c21063873c61
---
# FLASH_OPTR.IWDG_STDBY

**Independent watchdog counter freeze in Standby mode**

| | |
|---|---|
| Register | [[FLASH_OPTR]] |
| Bits | `[18]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_OPTR_IWDG_STDBY`, `FLASH_OPTR_IWDG_STDBY_Msk`, `FLASH_OPTR_IWDG_STDBY_Pos` |

## In C
```c
FLASH->OPTR |= FLASH_OPTR_IWDG_STDBY;    // set
FLASH->OPTR &= ~FLASH_OPTR_IWDG_STDBY;   // clear
if (FLASH->OPTR & FLASH_OPTR_IWDG_STDBY) { }  // test
```

## Related
- [[FLASH_OPTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
