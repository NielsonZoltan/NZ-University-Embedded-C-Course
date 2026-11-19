---
tags: [reference, bitfield, stm32l412, wwdg]
status: stub
gen: 6abcd1940833
---
# WWDG_SR.EWIF

**Early wakeup interrupt flag**

| | |
|---|---|
| Register | [[WWDG_SR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `WWDG_SR_EWIF`, `WWDG_SR_EWIF_Msk`, `WWDG_SR_EWIF_Pos` |

## In C
```c
WWDG->SR |= WWDG_SR_EWIF;    // set
WWDG->SR &= ~WWDG_SR_EWIF;   // clear
if (WWDG->SR & WWDG_SR_EWIF) { }  // test
```

## Driver functions that use it
[[LL_WWDG_ClearFlag_EWKUP]], [[LL_WWDG_IsActiveFlag_EWKUP]]

## Related
- [[WWDG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
