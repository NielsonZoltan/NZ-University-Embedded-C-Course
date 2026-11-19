---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 0c0df7ba48ec
---
# FLASH_SR.BSY

**Busy**

| | |
|---|---|
| Register | [[FLASH_SR]] |
| Bits | `[16]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_SR_BSY`, `FLASH_SR_BSY_Msk`, `FLASH_SR_BSY_Pos` |

## In C
```c
FLASH->SR |= FLASH_SR_BSY;    // set
FLASH->SR &= ~FLASH_SR_BSY;   // clear
if (FLASH->SR & FLASH_SR_BSY) { }  // test
```

## Related
- [[FLASH_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
