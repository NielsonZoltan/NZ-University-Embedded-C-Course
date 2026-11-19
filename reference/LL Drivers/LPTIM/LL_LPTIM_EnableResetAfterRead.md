---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 887b6380a293
---
# LL_LPTIM_EnableResetAfterRead

**Enable reset after read.**

```c
void LL_LPTIM_EnableResetAfterRead(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- After calling this function any read access to LPTIM_CNT register will asynchronously reset the LPTIM_CNT register content.

## Registers it touches
- [[LPTIM1_CR.RSTARE]] (`CR` `RSTARE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
