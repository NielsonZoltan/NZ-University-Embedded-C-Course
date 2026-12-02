---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 1beb29f75ea8
---
# RCC_PLLCFGR

**PLL configuration register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x00C` |
| Address | RCC: `0x4002100C` |
| Reset value | `0x00001000` |
| Access | read-write |
| In C (CMSIS) | `RCC->PLLCFGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:27] | [[RCC_PLLCFGR.PLLPDIV|PLLPDIV]] | read-write | Main PLL division factor for PLLSAI2CLK |
| [26:25] | [[RCC_PLLCFGR.PLLR|PLLR]] | read-write | Main PLL division factor for PLLCLK (system clock) |
| [24] | [[RCC_PLLCFGR.PLLREN|PLLREN]] | read-write | Main PLL PLLCLK output enable |
| [22:21] | [[RCC_PLLCFGR.PLLQ|PLLQ]] | read-write | Main PLL division factor for PLLUSB1CLK(48 MHz clock) |
| [20] | [[RCC_PLLCFGR.PLLQEN|PLLQEN]] | read-write | Main PLL PLLUSB1CLK output enable |
| [17] | [[RCC_PLLCFGR.PLLP|PLLP]] | read-write | Main PLL division factor for PLLSAI3CLK (SAI1 and SAI2 clock) |
| [16] | [[RCC_PLLCFGR.PLLPEN|PLLPEN]] | read-write | Main PLL PLLSAI3CLK output enable |
| [14:8] | [[RCC_PLLCFGR.PLLN|PLLN]] | read-write | Main PLL multiplication factor for VCO |
| [6:4] | [[RCC_PLLCFGR.PLLM|PLLM]] | read-write | Division factor for the main PLL and audio PLL (PLLSAI1 and PLLSAI2) input clock |
| [1:0] | [[RCC_PLLCFGR.PLLSRC|PLLSRC]] | read-write | Main PLL, PLLSAI1 and PLLSAI2 entry clock source |

## Driver functions that use it
[[LL_RCC_PLL_ConfigDomain_48M]], [[LL_RCC_PLL_ConfigDomain_SYS]], [[LL_RCC_PLL_DisableDomain_48M]], [[LL_RCC_PLL_DisableDomain_SAI]], [[LL_RCC_PLL_DisableDomain_SYS]], [[LL_RCC_PLL_EnableDomain_48M]], [[LL_RCC_PLL_EnableDomain_SAI]], [[LL_RCC_PLL_EnableDomain_SYS]], [[LL_RCC_PLL_GetDivider]], [[LL_RCC_PLL_GetMainSource]], [[LL_RCC_PLL_GetN]], [[LL_RCC_PLL_GetP]], [[LL_RCC_PLL_GetQ]], [[LL_RCC_PLL_GetR]], [[LL_RCC_PLL_IsEnabledDomain_48M]], [[LL_RCC_PLL_IsEnabledDomain_SAI]], [[LL_RCC_PLL_IsEnabledDomain_SYS]], [[LL_RCC_PLL_SetMainSource]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
