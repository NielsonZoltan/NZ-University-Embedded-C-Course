---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 34aaab6b9ff2
---
# FLASH_SR.EOP

**End of operation**

| | |
|---|---|
| Register | [[FLASH_SR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_SR_EOP`, `FLASH_SR_EOP_Msk`, `FLASH_SR_EOP_Pos` |

## In C
```c
FLASH->SR |= FLASH_SR_EOP;    // set
FLASH->SR &= ~FLASH_SR_EOP;   // clear
if (FLASH->SR & FLASH_SR_EOP) { }  // test
```

## Related
- [[FLASH_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
