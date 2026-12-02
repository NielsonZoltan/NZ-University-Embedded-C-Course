---
tags: [reference, function, ll, module-lptim]
status: stub
gen: a5893a4963b4
---
# LL_LPTIM_GetWaveform

**Get actual waveform shape**

```c
uint32_t LL_LPTIM_GetWaveform(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[LPTIM1_CFGR.WAVE]] (`CFGR` `WAVE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
