---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 7e71257c74fd
---
# RCC_CIFR

**Clock interrupt flag register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x01C` |
| Address | RCC: `0x4002101C` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `RCC->CIFR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[RCC_CIFR.HSI48RDYF|HSI48RDYF]] | read-only | HSI48 ready interrupt flag |
| [9] | [[RCC_CIFR.LSECSSF|LSECSSF]] | read-only | LSE Clock security system interrupt flag |
| [8] | [[RCC_CIFR.CSSF|CSSF]] | read-only | Clock security system interrupt flag |
| [5] | [[RCC_CIFR.PLLRDYF|PLLRDYF]] | read-only | PLL ready interrupt flag |
| [4] | [[RCC_CIFR.HSERDYF|HSERDYF]] | read-only | HSE ready interrupt flag |
| [3] | [[RCC_CIFR.HSIRDYF|HSIRDYF]] | read-only | HSI ready interrupt flag |
| [2] | [[RCC_CIFR.MSIRDYF|MSIRDYF]] | read-only | MSI ready interrupt flag |
| [1] | [[RCC_CIFR.LSERDYF|LSERDYF]] | read-only | LSE ready interrupt flag |
| [0] | [[RCC_CIFR.LSIRDYF|LSIRDYF]] | read-only | LSI ready interrupt flag |

## Driver functions that use it
[[LL_RCC_IsActiveFlag_HSECSS]], [[LL_RCC_IsActiveFlag_HSERDY]], [[LL_RCC_IsActiveFlag_HSIRDY]], [[LL_RCC_IsActiveFlag_LSECSS]], [[LL_RCC_IsActiveFlag_LSERDY]], [[LL_RCC_IsActiveFlag_LSIRDY]], [[LL_RCC_IsActiveFlag_MSIRDY]], [[LL_RCC_IsActiveFlag_PLLRDY]], [[LL_RCC_IsActiveFlag_PLLSAI1RDY]], [[LL_RCC_IsActiveFlag_PLLSAI2RDY]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
