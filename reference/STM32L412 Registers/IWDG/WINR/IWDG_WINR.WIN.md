---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: c5800ed5eae4
---
# IWDG_WINR.WIN

**Watchdog counter window value**

| | |
|---|---|
| Register | [[IWDG_WINR]] |
| Bits | `[11:0]` (12 bits) |
| Access | read-write |
| Reset value | `4095` (`0xFFF`) |
| CMSIS macros | `IWDG_WINR_WIN`, `IWDG_WINR_WIN_Msk`, `IWDG_WINR_WIN_Pos` |

## In C
```c
uint32_t v = (IWDG->WINR & IWDG_WINR_WIN_Msk) >> IWDG_WINR_WIN_Pos;  // read
IWDG->WINR = (IWDG->WINR & ~IWDG_WINR_WIN_Msk) | (new_value << IWDG_WINR_WIN_Pos);  // write
```

## Driver functions that use it
[[LL_IWDG_GetWindow]], [[LL_IWDG_SetWindow]]

## Related
- [[IWDG_WINR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
