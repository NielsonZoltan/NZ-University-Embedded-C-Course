---
tags: [reference, function, ll, module-tim]
status: stub
gen: 13141d9b2d2b
---
# LL_TIM_DisableBRK2

**Disable the break 2 function.**

```c
void LL_TIM_DisableBRK2(TIM_TypeDef *TIMx);
```

## Parameters
- `TIMx`: Timer instance

## Returns
None

## Notes from ST
- Macro IS_TIM_BKIN2_INSTANCE(TIMx) can be used to check whether or not a timer instance provides a second break input.

## Registers it touches
- [[TIM1_BDTR.BK2E]] (`BDTR` `BK2E`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
