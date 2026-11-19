---
tags: [reference, function, ll, module-comp]
status: stub
gen: be08ae439382
---
# LL_COMP_SetOutputBlankingSource

**Set comparator instance blanking source.**

```c
void LL_COMP_SetOutputBlankingSource(COMP_TypeDef *COMPx, uint32_t BlankingSource);
```

## Parameters
- `COMPx`: Comparator instance
- `BlankingSource`: This parameter can be one of the following values: LL_COMP_BLANKINGSRC_NONE LL_COMP_BLANKINGSRC_TIM1_OC5_COMP1 (1)(2) LL_COMP_BLANKINGSRC_TIM2_OC3_COMP1 (1)(2) LL_COMP_BLANKINGSRC_TIM3_OC3_COMP1 (1)(2) LL_COMP_BLANKINGSRC_TIM3_OC4_COMP2 (1)(3) LL_COMP_BLANKINGSRC_TIM8_OC5_COMP2 (1)(3) LL_COMP_BLANKINGSRC_TIM15_OC1_COMP2 (1)(3) (1) Parameter availability depending on timer availability on the selected device. (2) On STM32L4, parameter available only on comparator instance: COMP1. (3) On STM32L4, parameter available only on comparator instance: COMP2.

## Returns
None

## Notes from ST
- Blanking source may be specific to each comparator instance. Refer to description of parameters or to reference manual.
- Availability of parameters of blanking source from timer depends on timers availability on the selected device.

## Registers it touches
- `CSR` `BLANKING`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
