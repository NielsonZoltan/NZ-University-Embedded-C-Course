---
tags: [reference, function, ll, module-tim]
status: stub
gen: e6a0f410f2b5
---
# LL_TIM_BDTR_StructInit

**Set the fields of the Break and Dead Time configuration data structure to their default values.**

```c
void LL_TIM_BDTR_StructInit(LL_TIM_BDTR_InitTypeDef *TIM_BDTRInitStruct);
```

## Parameters
- `TIM_BDTRInitStruct`: pointer to a @ref LL_TIM_BDTR_InitTypeDef structure (Break and Dead Time configuration data structure)

## Returns
None

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
