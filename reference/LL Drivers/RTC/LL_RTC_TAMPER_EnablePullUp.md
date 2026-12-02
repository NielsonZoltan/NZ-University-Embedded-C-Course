---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 57efcb3597c1
---
# LL_RTC_TAMPER_EnablePullUp

**Enable RTC_TAMPx pull-up disable ( Precharge RTC_TAMPx pins before sampling)**

```c
void LL_RTC_TAMPER_EnablePullUp(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
None

## Registers it touches
- `TAMP_FLTCR` `TAMPPUDIS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
