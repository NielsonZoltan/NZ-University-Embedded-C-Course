---
tags: [reference, function, ll, module-tim]
status: stub
gen: 7bf6739504e0
---
# LL_TIM_HALLSENSOR_StructInit

**Set the fields of the TIMx Hall sensor interface configuration data structure to their default values.**

```c
void LL_TIM_HALLSENSOR_StructInit(LL_TIM_HALLSENSOR_InitTypeDef *TIM_HallSensorInitStruct);
```

## Parameters
- `TIM_HallSensorInitStruct`: pointer to a @ref LL_TIM_HALLSENSOR_InitTypeDef structure (HALL sensor interface configuration data structure)

## Returns
None

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
