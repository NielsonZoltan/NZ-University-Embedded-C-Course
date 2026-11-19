---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 1b614b1752ce
---
# RCC_CFGR.HPRE

**AHB prescaler**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[7:4]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_HPRE`, `RCC_CFGR_HPRE_Msk`, `RCC_CFGR_HPRE_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_HPRE_Msk) >> RCC_CFGR_HPRE_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_HPRE_Msk) | (new_value << RCC_CFGR_HPRE_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_GetAHBPrescaler]], [[LL_RCC_SetAHBPrescaler]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
