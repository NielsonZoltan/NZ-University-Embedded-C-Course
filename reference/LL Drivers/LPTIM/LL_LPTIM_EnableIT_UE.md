---
tags: [reference, function, ll, module-lptim]
status: stub
gen: d94f1ad76314
---
# LL_LPTIM_EnableIT_UE

**Enable update event interrupt (UEIE).**

```c
void LL_LPTIM_EnableIT_UE(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.UEIE]] (`IER` `UEIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
