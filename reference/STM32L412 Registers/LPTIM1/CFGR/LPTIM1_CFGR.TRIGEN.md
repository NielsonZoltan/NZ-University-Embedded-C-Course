---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 3a4db1c93b75
---
# LPTIM1_CFGR.TRIGEN

**Trigger enable and polarity**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[18:17]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_TRIGEN`, `LPTIM_CFGR_TRIGEN_Msk`, `LPTIM_CFGR_TRIGEN_Pos` |

## In C
```c
uint32_t v = (LPTIM1->CFGR & LPTIM_CFGR_TRIGEN_Msk) >> LPTIM_CFGR_TRIGEN_Pos;  // read
LPTIM1->CFGR = (LPTIM1->CFGR & ~LPTIM_CFGR_TRIGEN_Msk) | (new_value << LPTIM_CFGR_TRIGEN_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_ConfigTrigger]], [[LL_LPTIM_GetTriggerPolarity]], [[LL_LPTIM_TrigSw]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
