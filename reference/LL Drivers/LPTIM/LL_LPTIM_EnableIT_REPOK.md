---
tags: [reference, function, ll, module-lptim]
status: stub
gen: f88b5748386f
---
# LL_LPTIM_EnableIT_REPOK

**Enable repetition register update successfully completed interrupt (REPOKIE).**

```c
void LL_LPTIM_EnableIT_REPOK(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.REPOKIE]] (`IER` `REPOKIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
