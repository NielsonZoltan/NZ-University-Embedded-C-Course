---
tags: [reference, function, ll, module-tim]
status: stub
gen: 3ecfc1bebdbb
---
# LL_TIM_SetAutoReload

**Set the auto-reload value.**

```c
void LL_TIM_SetAutoReload(TIM_TypeDef *TIMx, uint32_t AutoReload);
```

## Parameters
- `TIMx`: Timer instance
- `AutoReload`: between Min_Data=0 and Max_Data=65535

## Returns
None

## Notes from ST
- The counter is blocked while the auto-reload value is null.
- Macro IS_TIM_32B_COUNTER_INSTANCE(TIMx) can be used to check whether or not a timer instance supports a 32 bits counter.
- Helper macro @ref __LL_TIM_CALC_ARR can be used to calculate the AutoReload parameter

## Registers it touches
- [[TIM1_ARR.ARR]] (`ARR` `ARR`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
