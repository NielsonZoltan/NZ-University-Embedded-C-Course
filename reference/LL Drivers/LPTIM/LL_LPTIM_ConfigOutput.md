---
tags: [reference, function, ll, module-lptim]
status: stub
gen: c24ce03cbe45
---
# LL_LPTIM_ConfigOutput

**Configure the LPTIM instance output (LPTIMx_OUT)**

```c
void LL_LPTIM_ConfigOutput(LPTIM_TypeDef *LPTIMx, uint32_t Waveform, uint32_t Polarity);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Waveform`: This parameter can be one of the following values: LL_LPTIM_OUTPUT_WAVEFORM_PWM LL_LPTIM_OUTPUT_WAVEFORM_SETONCE
- `Polarity`: This parameter can be one of the following values: LL_LPTIM_OUTPUT_POLARITY_REGULAR LL_LPTIM_OUTPUT_POLARITY_INVERSE

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- Regarding the LPTIM output polarity the change takes effect immediately, so the output default value will change immediately after the polarity is re-configured, even before the timer is enabled.

## Registers it touches
- [[LPTIM1_CFGR.WAVPOL]] (`CFGR` `WAVPOL`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
