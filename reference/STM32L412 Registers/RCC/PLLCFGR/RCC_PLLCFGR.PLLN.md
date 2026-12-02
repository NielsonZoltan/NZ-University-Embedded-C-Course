---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: c2fcce98815f
---
# RCC_PLLCFGR.PLLN

**Main PLL multiplication factor for VCO**

| | |
|---|---|
| Register | [[RCC_PLLCFGR]] |
| Bits | `[14:8]` (7 bits) |
| Access | read-write |
| Reset value | `16` (`0x10`) |
| CMSIS macros | `RCC_PLLCFGR_PLLN`, `RCC_PLLCFGR_PLLN_Msk`, `RCC_PLLCFGR_PLLN_Pos` |

## In C
```c
uint32_t v = (RCC->PLLCFGR & RCC_PLLCFGR_PLLN_Msk) >> RCC_PLLCFGR_PLLN_Pos;  // read
RCC->PLLCFGR = (RCC->PLLCFGR & ~RCC_PLLCFGR_PLLN_Msk) | (new_value << RCC_PLLCFGR_PLLN_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_PLL_GetN]]

## Related
- [[RCC_PLLCFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
