---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 35646f8b52ad
---
# LL_LPTIM_IsActiveFlag_ARROK

**Informs application whether the APB bus write operation to the LPTIMx_ARR register has been successfully completed. If so, a new one can be initiated.**

```c
uint32_t LL_LPTIM_IsActiveFlag_ARROK(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPTIM1_ISR.ARROK]] (`ISR` `ARROK`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
