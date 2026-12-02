---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 4f6185d2f32a
---
# LL_LPTIM_IsActiveFlag_DOWN

**Informs the application whether the counter direction has changed from up to down (when the LPTIM instance operates in encoder mode).**

```c
uint32_t LL_LPTIM_IsActiveFlag_DOWN(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPTIM1_ISR.DOWN]] (`ISR` `DOWN`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
