---
tags: [reference, function, ll, module-tim]
status: stub
gen: 2016e31daf8b
---
# LL_TIM_SetCounter

**Set the counter value.**

```c
void LL_TIM_SetCounter(TIM_TypeDef *TIMx, uint32_t Counter);
```

## Parameters
- `TIMx`: Timer instance
- `Counter`: Counter value (between Min_Data=0 and Max_Data=0xFFFF or 0xFFFFFFFF)

## Returns
None

## Notes from ST
- Macro IS_TIM_32B_COUNTER_INSTANCE(TIMx) can be used to check whether or not a timer instance supports a 32 bits counter.

## Registers it touches
- [[TIM1_CNT.CNT]] (`CNT` `CNT`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
