---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 50d163dd0b13
---
# LL_RCC_MSI_SetRange

**Configure the Internal Multi Speed oscillator (MSI) clock range in run mode.**

```c
void LL_RCC_MSI_SetRange(uint32_t Range);
```

## Parameters
- `Range`: This parameter can be one of the following values: LL_RCC_MSIRANGE_0 LL_RCC_MSIRANGE_1 LL_RCC_MSIRANGE_2 LL_RCC_MSIRANGE_3 LL_RCC_MSIRANGE_4 LL_RCC_MSIRANGE_5 LL_RCC_MSIRANGE_6 LL_RCC_MSIRANGE_7 LL_RCC_MSIRANGE_8 LL_RCC_MSIRANGE_9 LL_RCC_MSIRANGE_10 LL_RCC_MSIRANGE_11

## Returns
None

## Registers it touches
- [[RCC_CR.MSIRANGE]] (`CR` `MSIRANGE`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
