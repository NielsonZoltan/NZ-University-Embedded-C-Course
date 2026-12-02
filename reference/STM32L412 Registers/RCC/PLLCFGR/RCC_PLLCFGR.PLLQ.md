---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f6071732c884
---
# RCC_PLLCFGR.PLLQ

**Main PLL division factor for PLLUSB1CLK(48 MHz clock)**

| | |
|---|---|
| Register | [[RCC_PLLCFGR]] |
| Bits | `[22:21]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_PLLCFGR_PLLQ`, `RCC_PLLCFGR_PLLQ_Msk`, `RCC_PLLCFGR_PLLQ_Pos` |

## In C
```c
uint32_t v = (RCC->PLLCFGR & RCC_PLLCFGR_PLLQ_Msk) >> RCC_PLLCFGR_PLLQ_Pos;  // read
RCC->PLLCFGR = (RCC->PLLCFGR & ~RCC_PLLCFGR_PLLQ_Msk) | (new_value << RCC_PLLCFGR_PLLQ_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_PLL_ConfigDomain_48M]], [[LL_RCC_PLL_GetQ]]

## Related
- [[RCC_PLLCFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
