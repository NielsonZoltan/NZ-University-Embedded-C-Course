---
tags: [reference, function, ll, module-tim]
status: stub
gen: 2f181f8db604
---
# LL_TIM_IC_StructInit

**Set the fields of the TIMx input channel configuration data structure to their default values.**

```c
void LL_TIM_IC_StructInit(LL_TIM_IC_InitTypeDef *TIM_ICInitStruct);
```

## Parameters
- `TIM_ICInitStruct`: pointer to a @ref LL_TIM_IC_InitTypeDef structure (the input channel configuration data structure)

## Returns
None

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
