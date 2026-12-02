---
tags: [reference, function, ll, module-lptim]
status: stub
gen: a66c968b95b6
---
# LL_LPTIM_GetCounter

**Get actual counter value**

```c
uint32_t LL_LPTIM_GetCounter(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
Counter value

## Notes from ST
- When the LPTIM instance is running with an asynchronous clock, reading the LPTIMx_CNT register may return unreliable values. So in this case it is necessary to perform two consecutive read accesses and verify that the two returned values are identical.

## Registers it touches
- [[LPTIM1_CNT.CNT]] (`CNT` `CNT`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
