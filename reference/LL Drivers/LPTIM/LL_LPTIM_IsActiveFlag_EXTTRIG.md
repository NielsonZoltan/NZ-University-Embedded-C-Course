---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 3906cb500cbd
---
# LL_LPTIM_IsActiveFlag_EXTTRIG

**Inform application whether a valid edge on the selected external trigger input has occurred.**

```c
uint32_t LL_LPTIM_IsActiveFlag_EXTTRIG(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPTIM1_ISR.EXTTRIG]] (`ISR` `EXTTRIG`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
