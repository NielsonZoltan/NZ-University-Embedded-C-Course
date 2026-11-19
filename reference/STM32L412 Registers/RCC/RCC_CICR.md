---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: f741038bf739
---
# RCC_CICR

**Clock interrupt clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x020` |
| Address | RCC: `0x40021020` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `RCC->CICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[RCC_CICR.HSI48RDYC|HSI48RDYC]] | write-only | HSI48 oscillator ready interrupt clear |
| [9] | [[RCC_CICR.LSECSSC|LSECSSC]] | write-only | LSE Clock security system interrupt clear |
| [8] | [[RCC_CICR.CSSC|CSSC]] | write-only | Clock security system interrupt clear |
| [5] | [[RCC_CICR.PLLRDYC|PLLRDYC]] | write-only | PLL ready interrupt clear |
| [4] | [[RCC_CICR.HSERDYC|HSERDYC]] | write-only | HSE ready interrupt clear |
| [3] | [[RCC_CICR.HSIRDYC|HSIRDYC]] | write-only | HSI ready interrupt clear |
| [2] | [[RCC_CICR.MSIRDYC|MSIRDYC]] | write-only | MSI ready interrupt clear |
| [1] | [[RCC_CICR.LSERDYC|LSERDYC]] | write-only | LSE ready interrupt clear |
| [0] | [[RCC_CICR.LSIRDYC|LSIRDYC]] | write-only | LSI ready interrupt clear |

## Driver functions that use it
[[LL_RCC_ClearFlag_HSECSS]], [[LL_RCC_ClearFlag_HSERDY]], [[LL_RCC_ClearFlag_HSI48RDY]], [[LL_RCC_ClearFlag_HSIRDY]], [[LL_RCC_ClearFlag_LSECSS]], [[LL_RCC_ClearFlag_LSERDY]], [[LL_RCC_ClearFlag_LSIRDY]], [[LL_RCC_ClearFlag_MSIRDY]], [[LL_RCC_ClearFlag_PLLRDY]], [[LL_RCC_ClearFlag_PLLSAI1RDY]], [[LL_RCC_ClearFlag_PLLSAI2RDY]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
