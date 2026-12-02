---
tags: [reference, function, ll, module-tim]
status: stub
gen: 04ed1f7648d4
---
# LL_TIM_SetOnePulseMode

**Set one pulse mode (one shot v.s. repetitive).**

```c
void LL_TIM_SetOnePulseMode(TIM_TypeDef *TIMx, uint32_t OnePulseMode);
```

## Parameters
- `TIMx`: Timer instance
- `OnePulseMode`: This parameter can be one of the following values: LL_TIM_ONEPULSEMODE_SINGLE LL_TIM_ONEPULSEMODE_REPETITIVE

## Returns
None

## Registers it touches
- [[TIM1_CR1.OPM]] (`CR1` `OPM`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
