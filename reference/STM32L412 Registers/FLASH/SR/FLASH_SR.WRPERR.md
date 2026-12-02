---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 44f5c949cf72
---
# FLASH_SR.WRPERR

**Write protected error**

| | |
|---|---|
| Register | [[FLASH_SR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_SR_WRPERR`, `FLASH_SR_WRPERR_Msk`, `FLASH_SR_WRPERR_Pos` |

## In C
```c
FLASH->SR |= FLASH_SR_WRPERR;    // set
FLASH->SR &= ~FLASH_SR_WRPERR;   // clear
if (FLASH->SR & FLASH_SR_WRPERR) { }  // test
```

## Related
- [[FLASH_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
