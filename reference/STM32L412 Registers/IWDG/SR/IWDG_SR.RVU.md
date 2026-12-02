---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: 8f0c1d7f1859
---
# IWDG_SR.RVU

**Watchdog counter reload value update**

| | |
|---|---|
| Register | [[IWDG_SR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `IWDG_SR_RVU`, `IWDG_SR_RVU_Msk`, `IWDG_SR_RVU_Pos` |

## In C
```c
IWDG->SR |= IWDG_SR_RVU;    // set
IWDG->SR &= ~IWDG_SR_RVU;   // clear
if (IWDG->SR & IWDG_SR_RVU) { }  // test
```

## Driver functions that use it
[[LL_IWDG_IsActiveFlag_RVU]]

## Related
- [[IWDG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
