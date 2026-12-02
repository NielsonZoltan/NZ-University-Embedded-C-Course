---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 575fbaf7f726
---
# FLASH_SR.PGSERR

**Programming sequence error**

| | |
|---|---|
| Register | [[FLASH_SR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_SR_PGSERR`, `FLASH_SR_PGSERR_Msk`, `FLASH_SR_PGSERR_Pos` |

## In C
```c
FLASH->SR |= FLASH_SR_PGSERR;    // set
FLASH->SR &= ~FLASH_SR_PGSERR;   // clear
if (FLASH->SR & FLASH_SR_PGSERR) { }  // test
```

## Related
- [[FLASH_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
