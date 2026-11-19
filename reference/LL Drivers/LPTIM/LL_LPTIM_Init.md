---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 31f46283572e
---
# LL_LPTIM_Init

**Configure the LPTIMx peripheral according to the specified parameters.**

```c
ErrorStatus LL_LPTIM_Init(LPTIM_TypeDef *LPTIMx, const LL_LPTIM_InitTypeDef *LPTIM_InitStruct);
```

## Parameters
- `LPTIMx`: LP Timer Instance
- `LPTIM_InitStruct`: pointer to a @ref LL_LPTIM_InitTypeDef structure

## Returns
An ErrorStatus enumeration value: - SUCCESS: LPTIMx instance has been initialized - ERROR: LPTIMx instance hasn't been initialized

## Notes from ST
- LL_LPTIM_Init can only be called when the LPTIM instance is disabled.
- LPTIMx can be disabled using unitary function @ref LL_LPTIM_Disable().

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.c`
