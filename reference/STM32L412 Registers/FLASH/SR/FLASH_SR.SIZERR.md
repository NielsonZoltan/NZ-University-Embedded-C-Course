---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 639134201891
---
# FLASH_SR.SIZERR

**Size error**

| | |
|---|---|
| Register | [[FLASH_SR]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_SR_SIZERR`, `FLASH_SR_SIZERR_Msk`, `FLASH_SR_SIZERR_Pos` |

## In C
```c
FLASH->SR |= FLASH_SR_SIZERR;    // set
FLASH->SR &= ~FLASH_SR_SIZERR;   // clear
if (FLASH->SR & FLASH_SR_SIZERR) { }  // test
```

## Related
- [[FLASH_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
