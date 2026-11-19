---
tags: [reference, function, ll, module-rcc]
status: stub
gen: d9e23963d7e3
---
# LL_RCC_SetSAIClockSource

**Configure SAIx clock source**

```c
void LL_RCC_SetSAIClockSource(uint32_t SAIxSource);
```

## Parameters
- `SAIxSource`: This parameter can be one of the following values: LL_RCC_SAI1_CLKSOURCE_PLLSAI1 LL_RCC_SAI1_CLKSOURCE_PLLSAI2 (*) LL_RCC_SAI1_CLKSOURCE_PLL LL_RCC_SAI1_CLKSOURCE_PIN LL_RCC_SAI2_CLKSOURCE_PLLSAI1 (*) LL_RCC_SAI2_CLKSOURCE_PLLSAI2 (*) LL_RCC_SAI2_CLKSOURCE_PLL (*) LL_RCC_SAI2_CLKSOURCE_PIN (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `SAIxSEL`)
- [[RCC_CCIPR]] (`CCIPR` `SAIxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
