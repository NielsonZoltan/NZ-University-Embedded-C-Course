---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: ae6305f15e68
---
# RCC_CIER

**Clock interrupt enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x018` |
| Address | RCC: `0x40021018` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->CIER` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[RCC_CIER.HSI48RDYIE|HSI48RDYIE]] | read-write | HSI48 ready interrupt enable |
| [9] | [[RCC_CIER.LSECSSIE|LSECSSIE]] | read-write | LSE clock security system interrupt enable |
| [5] | [[RCC_CIER.PLLRDYIE|PLLRDYIE]] | read-write | PLL ready interrupt enable |
| [4] | [[RCC_CIER.HSERDYIE|HSERDYIE]] | read-write | HSE ready interrupt enable |
| [3] | [[RCC_CIER.HSIRDYIE|HSIRDYIE]] | read-write | HSI ready interrupt enable |
| [2] | [[RCC_CIER.MSIRDYIE|MSIRDYIE]] | read-write | MSI ready interrupt enable |
| [1] | [[RCC_CIER.LSERDYIE|LSERDYIE]] | read-write | LSE ready interrupt enable |
| [0] | [[RCC_CIER.LSIRDYIE|LSIRDYIE]] | read-write | LSI ready interrupt enable |

## Driver functions that use it
[[LL_RCC_DisableIT_HSERDY]], [[LL_RCC_DisableIT_HSI48RDY]], [[LL_RCC_DisableIT_HSIRDY]], [[LL_RCC_DisableIT_LSECSS]], [[LL_RCC_DisableIT_LSERDY]], [[LL_RCC_DisableIT_LSIRDY]], [[LL_RCC_DisableIT_MSIRDY]], [[LL_RCC_DisableIT_PLLRDY]], [[LL_RCC_DisableIT_PLLSAI1RDY]], [[LL_RCC_DisableIT_PLLSAI2RDY]], [[LL_RCC_EnableIT_HSERDY]], [[LL_RCC_EnableIT_HSI48RDY]], [[LL_RCC_EnableIT_HSIRDY]], [[LL_RCC_EnableIT_LSECSS]], [[LL_RCC_EnableIT_LSERDY]], [[LL_RCC_EnableIT_LSIRDY]], [[LL_RCC_EnableIT_MSIRDY]], [[LL_RCC_EnableIT_PLLRDY]], [[LL_RCC_EnableIT_PLLSAI1RDY]], [[LL_RCC_EnableIT_PLLSAI2RDY]], [[LL_RCC_IsEnabledIT_HSERDY]], [[LL_RCC_IsEnabledIT_HSI48RDY]], [[LL_RCC_IsEnabledIT_HSIRDY]], [[LL_RCC_IsEnabledIT_LSECSS]], [[LL_RCC_IsEnabledIT_LSERDY]], [[LL_RCC_IsEnabledIT_LSIRDY]], [[LL_RCC_IsEnabledIT_MSIRDY]], [[LL_RCC_IsEnabledIT_PLLRDY]], [[LL_RCC_IsEnabledIT_PLLSAI1RDY]], [[LL_RCC_IsEnabledIT_PLLSAI2RDY]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
