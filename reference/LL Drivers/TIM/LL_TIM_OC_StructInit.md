---
tags: [reference, function, ll, module-tim]
status: stub
gen: 25d22169d9d4
---
# LL_TIM_OC_StructInit

**Set the fields of the TIMx output channel configuration data structure to their default values.**

```c
void LL_TIM_OC_StructInit(LL_TIM_OC_InitTypeDef *TIM_OC_InitStruct);
```

## Parameters
- `TIM_OC_InitStruct`: pointer to a @ref LL_TIM_OC_InitTypeDef structure (the output channel configuration data structure)

## Returns
None

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
