---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 1fc925ac565b
---
# LL_RTC_TAMPER_GetPrecharge

**Get RTC_TAMPx precharge duration**

```c
uint32_t LL_RTC_TAMPER_GetPrecharge(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `TAMP_FLTCR` `TAMPPRCH`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
