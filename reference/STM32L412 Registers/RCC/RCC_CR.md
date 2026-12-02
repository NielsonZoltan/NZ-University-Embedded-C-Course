---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: ce9f3599bb76
---
# RCC_CR

**Clock control register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x000` |
| Address | RCC: `0x40021000` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RCC->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [25] | [[RCC_CR.PLLRDY|PLLRDY]] | read-only | Main PLL clock ready flag |
| [24] | [[RCC_CR.PLLON|PLLON]] | read-write | Main PLL enable |
| [19] | [[RCC_CR.CSSON|CSSON]] | write-only | Clock security system enable |
| [18] | [[RCC_CR.HSEBYP|HSEBYP]] | read-write | HSE crystal oscillator bypass |
| [17] | [[RCC_CR.HSERDY|HSERDY]] | read-only | HSE clock ready flag |
| [16] | [[RCC_CR.HSEON|HSEON]] | read-write | HSE clock enable |
| [11] | [[RCC_CR.HSIASFS|HSIASFS]] | read-write | HSI automatic start from Stop |
| [10] | [[RCC_CR.HSIRDY|HSIRDY]] | read-only | HSI clock ready flag |
| [9] | [[RCC_CR.HSIKERON|HSIKERON]] | read-write | HSI always enable for peripheral kernels |
| [8] | [[RCC_CR.HSION|HSION]] | read-write | HSI clock enable |
| [7:4] | [[RCC_CR.MSIRANGE|MSIRANGE]] | read-write | MSI clock ranges |
| [3] | [[RCC_CR.MSIRGSEL|MSIRGSEL]] | write-only | MSI clock range selection |
| [2] | [[RCC_CR.MSIPLLEN|MSIPLLEN]] | read-write | MSI clock PLL enable |
| [1] | [[RCC_CR.MSIRDY|MSIRDY]] | read-only | MSI clock ready flag |
| [0] | [[RCC_CR.MSION|MSION]] | read-write | MSI clock enable |

## Driver functions that use it
[[LL_RCC_HSE_Disable]], [[LL_RCC_HSE_DisableBypass]], [[LL_RCC_HSE_Enable]], [[LL_RCC_HSE_EnableBypass]], [[LL_RCC_HSE_EnableCSS]], [[LL_RCC_HSE_IsReady]], [[LL_RCC_HSI_Disable]], [[LL_RCC_HSI_DisableAutoFromStop]], [[LL_RCC_HSI_DisableInStopMode]], [[LL_RCC_HSI_Enable]], [[LL_RCC_HSI_EnableAutoFromStop]], [[LL_RCC_HSI_EnableInStopMode]], [[LL_RCC_HSI_IsEnabledInStopMode]], [[LL_RCC_HSI_IsReady]], [[LL_RCC_MSI_Disable]], [[LL_RCC_MSI_DisablePLLMode]], [[LL_RCC_MSI_Enable]], [[LL_RCC_MSI_EnablePLLMode]], [[LL_RCC_MSI_EnableRangeSelection]], [[LL_RCC_MSI_GetRange]], [[LL_RCC_MSI_IsEnabledRangeSelect]], [[LL_RCC_MSI_IsReady]], [[LL_RCC_MSI_SetRange]], [[LL_RCC_PLLSAI1_Disable]], [[LL_RCC_PLLSAI1_Enable]], [[LL_RCC_PLLSAI1_IsReady]], [[LL_RCC_PLLSAI2_Disable]], [[LL_RCC_PLLSAI2_Enable]], [[LL_RCC_PLLSAI2_IsReady]], [[LL_RCC_PLL_Disable]], [[LL_RCC_PLL_Enable]], [[LL_RCC_PLL_IsReady]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
