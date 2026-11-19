---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: 838a62343a80
---
# IWDG_SR.WVU

**Watchdog counter window value update**

| | |
|---|---|
| Register | [[IWDG_SR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `IWDG_SR_WVU`, `IWDG_SR_WVU_Msk`, `IWDG_SR_WVU_Pos` |

## In C
```c
IWDG->SR |= IWDG_SR_WVU;    // set
IWDG->SR &= ~IWDG_SR_WVU;   // clear
if (IWDG->SR & IWDG_SR_WVU) { }  // test
```

## Driver functions that use it
[[LL_IWDG_IsActiveFlag_WVU]], [[LL_IWDG_IsReady]]

## Related
- [[IWDG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
