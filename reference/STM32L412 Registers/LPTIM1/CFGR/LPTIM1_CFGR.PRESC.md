---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: a2a7ea87969c
---
# LPTIM1_CFGR.PRESC

**Clock prescaler**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[11:9]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_PRESC`, `LPTIM_CFGR_PRESC_Msk`, `LPTIM_CFGR_PRESC_Pos` |

## In C
```c
uint32_t v = (LPTIM1->CFGR & LPTIM_CFGR_PRESC_Msk) >> LPTIM_CFGR_PRESC_Pos;  // read
LPTIM1->CFGR = (LPTIM1->CFGR & ~LPTIM_CFGR_PRESC_Msk) | (new_value << LPTIM_CFGR_PRESC_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_GetPrescaler]], [[LL_LPTIM_SetPrescaler]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
