---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: bf7246170c98
---
# RCC_CFGR.SW

**System clock switch**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[1:0]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_SW`, `RCC_CFGR_SW_Msk`, `RCC_CFGR_SW_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_SW_Msk) >> RCC_CFGR_SW_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_SW_Msk) | (new_value << RCC_CFGR_SW_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_SetSysClkSource]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
