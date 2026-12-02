---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 908233200bb2
---
# LL_LPTIM_EnableTimeout

**Enable the timeout function**

```c
void LL_LPTIM_EnableTimeout(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- The first trigger event will start the timer, any successive trigger event will reset the counter and the timer will restart.
- The timeout value corresponds to the compare value; if no trigger occurs within the expected time frame, the MCU is waked-up by the compare match event.

## Registers it touches
- [[LPTIM1_CFGR.TIMOUT]] (`CFGR` `TIMOUT`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
