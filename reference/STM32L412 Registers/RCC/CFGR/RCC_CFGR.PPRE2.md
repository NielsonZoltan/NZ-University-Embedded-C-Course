---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 1e2ec72cbca2
---
# RCC_CFGR.PPRE2

**APB high-speed prescaler (APB2)**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[13:11]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_PPRE2`, `RCC_CFGR_PPRE2_Msk`, `RCC_CFGR_PPRE2_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_PPRE2_Msk) >> RCC_CFGR_PPRE2_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_PPRE2_Msk) | (new_value << RCC_CFGR_PPRE2_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_GetAPB2Prescaler]], [[LL_RCC_SetAPB2Prescaler]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
