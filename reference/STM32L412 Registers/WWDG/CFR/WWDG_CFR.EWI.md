---
tags: [reference, bitfield, stm32l412, wwdg]
status: stub
gen: 710edb6f8479
---
# WWDG_CFR.EWI

**Early wakeup interrupt**

| | |
|---|---|
| Register | [[WWDG_CFR]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `WWDG_CFR_EWI`, `WWDG_CFR_EWI_Msk`, `WWDG_CFR_EWI_Pos` |

## In C
```c
WWDG->CFR |= WWDG_CFR_EWI;    // set
WWDG->CFR &= ~WWDG_CFR_EWI;   // clear
if (WWDG->CFR & WWDG_CFR_EWI) { }  // test
```

## Driver functions that use it
[[LL_WWDG_EnableIT_EWKUP]], [[LL_WWDG_IsEnabledIT_EWKUP]]

## Related
- [[WWDG_CFR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
