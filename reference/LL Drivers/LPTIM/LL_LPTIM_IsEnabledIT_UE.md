---
tags: [reference, function, ll, module-lptim]
status: stub
gen: aca8a4bb9087
---
# LL_LPTIM_IsEnabledIT_UE

**Indicates whether the update event interrupt (UEIE) is enabled.**

```c
uint32_t LL_LPTIM_IsEnabledIT_UE(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance @ retval State of bit(1 or 0).

## Registers it touches
- [[LPTIM1_IER.UEIE]] (`IER` `UEIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
