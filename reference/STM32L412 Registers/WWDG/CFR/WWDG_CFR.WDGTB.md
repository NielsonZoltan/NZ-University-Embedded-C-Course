---
tags: [reference, bitfield, stm32l412, wwdg]
status: stub
gen: ba4aa8e6fc6a
---
# WWDG_CFR.WDGTB

**Timer base**

| | |
|---|---|
| Register | [[WWDG_CFR]] |
| Bits | `[8:7]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `WWDG_CFR_WDGTB`, `WWDG_CFR_WDGTB_Msk`, `WWDG_CFR_WDGTB_Pos` |

## In C
```c
uint32_t v = (WWDG->CFR & WWDG_CFR_WDGTB_Msk) >> WWDG_CFR_WDGTB_Pos;  // read
WWDG->CFR = (WWDG->CFR & ~WWDG_CFR_WDGTB_Msk) | (new_value << WWDG_CFR_WDGTB_Pos);  // write
```

## Driver functions that use it
[[LL_WWDG_GetPrescaler]], [[LL_WWDG_SetPrescaler]]

## Related
- [[WWDG_CFR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
