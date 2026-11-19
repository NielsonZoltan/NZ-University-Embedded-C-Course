---
tags: [reference, function, ll, module-tim]
status: stub
gen: a8707dc178db
---
# LL_TIM_SetUpdateSource

**Set update event source**

```c
void LL_TIM_SetUpdateSource(TIM_TypeDef *TIMx, uint32_t UpdateSource);
```

## Parameters
- `TIMx`: Timer instance
- `UpdateSource`: This parameter can be one of the following values: LL_TIM_UPDATESOURCE_REGULAR LL_TIM_UPDATESOURCE_COUNTER

## Returns
None

## Notes from ST
- Update event source set to LL_TIM_UPDATESOURCE_REGULAR: any of the following events generate an update interrupt or DMA request if enabled: - Counter overflow/underflow - Setting the UG bit - Update generation through the slave mode controller
- Update event source set to LL_TIM_UPDATESOURCE_COUNTER: only counter overflow/underflow generates an update interrupt or DMA request if enabled.

## Registers it touches
- [[TIM1_CR1.URS]] (`CR1` `URS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
