---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 3ec478476b6f
---
# RCC_PLLCFGR.PLLM

**Division factor for the main PLL and audio PLL (PLLSAI1 and PLLSAI2) input clock**

| | |
|---|---|
| Register | [[RCC_PLLCFGR]] |
| Bits | `[6:4]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_PLLCFGR_PLLM`, `RCC_PLLCFGR_PLLM_Msk`, `RCC_PLLCFGR_PLLM_Pos` |

## In C
```c
uint32_t v = (RCC->PLLCFGR & RCC_PLLCFGR_PLLM_Msk) >> RCC_PLLCFGR_PLLM_Pos;  // read
RCC->PLLCFGR = (RCC->PLLCFGR & ~RCC_PLLCFGR_PLLM_Msk) | (new_value << RCC_PLLCFGR_PLLM_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_PLL_GetDivider]]

## Related
- [[RCC_PLLCFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
