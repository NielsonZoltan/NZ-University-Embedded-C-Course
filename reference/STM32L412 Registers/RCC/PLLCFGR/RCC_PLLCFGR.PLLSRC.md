---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 267bc71a4b3d
---
# RCC_PLLCFGR.PLLSRC

**Main PLL, PLLSAI1 and PLLSAI2 entry clock source**

| | |
|---|---|
| Register | [[RCC_PLLCFGR]] |
| Bits | `[1:0]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_PLLCFGR_PLLSRC`, `RCC_PLLCFGR_PLLSRC_Msk`, `RCC_PLLCFGR_PLLSRC_Pos` |

## In C
```c
uint32_t v = (RCC->PLLCFGR & RCC_PLLCFGR_PLLSRC_Msk) >> RCC_PLLCFGR_PLLSRC_Pos;  // read
RCC->PLLCFGR = (RCC->PLLCFGR & ~RCC_PLLCFGR_PLLSRC_Msk) | (new_value << RCC_PLLCFGR_PLLSRC_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_PLL_GetMainSource]], [[LL_RCC_PLL_SetMainSource]]

## Related
- [[RCC_PLLCFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
