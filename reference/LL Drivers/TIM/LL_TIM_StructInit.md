---
tags: [reference, function, ll, module-tim]
status: stub
gen: ee70c3dbdb90
---
# LL_TIM_StructInit

**Set the fields of the time base unit configuration data structure to their default values.**

```c
void LL_TIM_StructInit(LL_TIM_InitTypeDef *TIM_InitStruct);
```

## Parameters
- `TIM_InitStruct`: pointer to a @ref LL_TIM_InitTypeDef structure (time base unit configuration data structure)

## Returns
None

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
