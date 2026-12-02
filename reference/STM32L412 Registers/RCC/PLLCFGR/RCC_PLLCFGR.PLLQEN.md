---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: fc371af95cc8
---
# RCC_PLLCFGR.PLLQEN

**Main PLL PLLUSB1CLK output enable**

| | |
|---|---|
| Register | [[RCC_PLLCFGR]] |
| Bits | `[20]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_PLLCFGR_PLLQEN`, `RCC_PLLCFGR_PLLQEN_Msk`, `RCC_PLLCFGR_PLLQEN_Pos` |

## In C
```c
RCC->PLLCFGR |= RCC_PLLCFGR_PLLQEN;    // set
RCC->PLLCFGR &= ~RCC_PLLCFGR_PLLQEN;   // clear
if (RCC->PLLCFGR & RCC_PLLCFGR_PLLQEN) { }  // test
```

## Driver functions that use it
[[LL_RCC_PLL_DisableDomain_48M]], [[LL_RCC_PLL_EnableDomain_48M]], [[LL_RCC_PLL_IsEnabledDomain_48M]]

## Related
- [[RCC_PLLCFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
