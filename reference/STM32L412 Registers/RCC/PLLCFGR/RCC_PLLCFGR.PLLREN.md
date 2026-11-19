---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f790283d18b9
---
# RCC_PLLCFGR.PLLREN

**Main PLL PLLCLK output enable**

| | |
|---|---|
| Register | [[RCC_PLLCFGR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_PLLCFGR_PLLREN`, `RCC_PLLCFGR_PLLREN_Msk`, `RCC_PLLCFGR_PLLREN_Pos` |

## In C
```c
RCC->PLLCFGR |= RCC_PLLCFGR_PLLREN;    // set
RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLREN;   // clear
if (RCC->PLLCFGR & RCC_PLLCFGR_PLLREN) { }  // test
```

## Driver functions that use it
[[LL_RCC_PLL_DisableDomain_SYS]], [[LL_RCC_PLL_EnableDomain_SYS]], [[LL_RCC_PLL_IsEnabledDomain_SYS]]

## Related
- [[RCC_PLLCFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
