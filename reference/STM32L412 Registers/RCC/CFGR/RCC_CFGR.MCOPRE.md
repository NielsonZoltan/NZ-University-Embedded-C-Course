---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: bee07f18c277
---
# RCC_CFGR.MCOPRE

**Microcontroller clock output prescaler**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[30:28]` (3 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_MCOPRE`, `RCC_CFGR_MCOPRE_Msk`, `RCC_CFGR_MCOPRE_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_MCOPRE_Msk) >> RCC_CFGR_MCOPRE_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_MCOPRE_Msk) | (new_value << RCC_CFGR_MCOPRE_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_ConfigMCO]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
