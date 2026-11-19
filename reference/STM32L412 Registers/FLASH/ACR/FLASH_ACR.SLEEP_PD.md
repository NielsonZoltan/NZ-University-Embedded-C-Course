---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: f6631230a9a2
---
# FLASH_ACR.SLEEP_PD

**Flash Power-down mode during Low-power sleep mode**

| | |
|---|---|
| Register | [[FLASH_ACR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ACR_SLEEP_PD`, `FLASH_ACR_SLEEP_PD_Msk`, `FLASH_ACR_SLEEP_PD_Pos` |

## In C
```c
FLASH->ACR |= FLASH_ACR_SLEEP_PD;    // set
FLASH->ACR &= ~FLASH_ACR_SLEEP_PD;   // clear
if (FLASH->ACR & FLASH_ACR_SLEEP_PD) { }  // test
```

## Related
- [[FLASH_ACR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
