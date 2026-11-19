---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 757676299201
---
# HAL_RCC_MCOConfig

**Select the clock source to output on MCO pin(PA8).**

```c
void HAL_RCC_MCOConfig( uint32_t RCC_MCOx, uint32_t RCC_MCOSource, uint32_t RCC_MCODiv);
```

## Parameters
- `RCC_MCOx`: specifies the output direction for the clock source. For STM32L4xx family this parameter can have only one value: RCC_MCO1 Clock source to output on MCO1 pin(PA8).
- `RCC_MCOSource`: specifies the clock source to output. This parameter can be one of the following values: RCC_MCO1SOURCE_NOCLOCK MCO output disabled, no clock on MCO RCC_MCO1SOURCE_SYSCLK system clock selected as MCO source RCC_MCO1SOURCE_MSI MSI clock selected as MCO source RCC_MCO1SOURCE_HSI HSI clock selected as MCO source RCC_MCO1SOURCE_HSE HSE clock selected as MCO source RCC_MCO1SOURCE_PLLCLK main PLL clock selected as MCO source RCC_MCO1SOURCE_LSI LSI clock selected as MCO source RCC_MCO1SOURCE_LSE LSE clock selected as MCO source
- `RCC_MCODiv`: specifies the MCO prescaler. This parameter can be one of the following values: RCC_MCODIV_1 no division applied to MCO clock RCC_MCODIV_2 division by 2 applied to MCO clock RCC_MCODIV_4 division by 4 applied to MCO clock RCC_MCODIV_8 division by 8 applied to MCO clock RCC_MCODIV_16 division by 16 applied to MCO clock

## Returns
None

## Notes from ST
- PA8 should be configured in alternate function mode.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
