---
tags: [reference, function, ll, module-lptim]
status: stub
gen: ec07a7bf7a94
---
# LL_LPTIM_SetWaveform

**Set waveform shape**

```c
void LL_LPTIM_SetWaveform(LPTIM_TypeDef *LPTIMx, uint32_t Waveform);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Waveform`: This parameter can be one of the following values: LL_LPTIM_OUTPUT_WAVEFORM_PWM LL_LPTIM_OUTPUT_WAVEFORM_SETONCE

## Returns
None

## Registers it touches
- [[LPTIM1_CFGR.WAVE]] (`CFGR` `WAVE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
