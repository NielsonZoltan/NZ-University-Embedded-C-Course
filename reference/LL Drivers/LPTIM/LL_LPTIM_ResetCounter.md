---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 3bb065b070ca
---
# LL_LPTIM_ResetCounter

**Reset of the LPTIM_CNT counter register (synchronous).**

```c
void LL_LPTIM_ResetCounter(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- Due to the synchronous nature of this reset, it only takes place after a synchronization delay of 3 LPTIM core clock cycles (LPTIM core clock may be different from APB clock).
- COUNTRST is automatically cleared by hardware

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
