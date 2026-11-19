---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: a2bbe32b9bcc
---
# IWDG_SR.PVU

**Watchdog prescaler value update**

| | |
|---|---|
| Register | [[IWDG_SR]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `IWDG_SR_PVU`, `IWDG_SR_PVU_Msk`, `IWDG_SR_PVU_Pos` |

## In C
```c
IWDG->SR |= IWDG_SR_PVU;    // set
IWDG->SR &= ~IWDG_SR_PVU;   // clear
if (IWDG->SR & IWDG_SR_PVU) { }  // test
```

## Driver functions that use it
[[LL_IWDG_IsActiveFlag_PVU]]

## Related
- [[IWDG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
