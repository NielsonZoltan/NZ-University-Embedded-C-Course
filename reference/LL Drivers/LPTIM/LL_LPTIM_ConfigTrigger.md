---
tags: [reference, function, ll, module-lptim]
status: stub
gen: aa72dc953db1
---
# LL_LPTIM_ConfigTrigger

**Configure the external trigger used as a trigger event for the LPTIM.**

```c
void LL_LPTIM_ConfigTrigger(LPTIM_TypeDef *LPTIMx, uint32_t Source, uint32_t Filter, uint32_t Polarity);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `Source`: This parameter can be one of the following values: LL_LPTIM_TRIG_SOURCE_GPIO LL_LPTIM_TRIG_SOURCE_RTCALARMA LL_LPTIM_TRIG_SOURCE_RTCALARMB LL_LPTIM_TRIG_SOURCE_RTCTAMP1 LL_LPTIM_TRIG_SOURCE_RTCTAMP2 LL_LPTIM_TRIG_SOURCE_RTCTAMP3 LL_LPTIM_TRIG_SOURCE_COMP1 LL_LPTIM_TRIG_SOURCE_COMP2
- `Filter`: This parameter can be one of the following values: LL_LPTIM_TRIG_FILTER_NONE LL_LPTIM_TRIG_FILTER_2 LL_LPTIM_TRIG_FILTER_4 LL_LPTIM_TRIG_FILTER_8
- `Polarity`: This parameter can be one of the following values: LL_LPTIM_TRIG_POLARITY_RISING LL_LPTIM_TRIG_POLARITY_FALLING LL_LPTIM_TRIG_POLARITY_RISING_FALLING

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- An internal clock source must be present when a digital filter is required for the trigger.

## Registers it touches
- [[LPTIM1_CFGR.TRIGEN]] (`CFGR` `TRIGEN`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
