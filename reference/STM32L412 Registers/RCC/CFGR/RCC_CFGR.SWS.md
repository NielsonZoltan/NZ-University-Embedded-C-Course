---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9456bfde5aad
---
# RCC_CFGR.SWS

**System clock switch status**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[3:2]` (2 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_SWS`, `RCC_CFGR_SWS_Msk`, `RCC_CFGR_SWS_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_SWS_Msk) >> RCC_CFGR_SWS_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_SWS_Msk) | (new_value << RCC_CFGR_SWS_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_GetSysClkSource]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
