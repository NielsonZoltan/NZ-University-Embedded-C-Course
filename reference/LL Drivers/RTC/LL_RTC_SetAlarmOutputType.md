---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 056c39a923f7
---
# LL_RTC_SetAlarmOutputType

**Set RTC_ALARM output type (ALARM in push-pull or open-drain output)**

```c
void LL_RTC_SetAlarmOutputType(RTC_TypeDef *RTCx, uint32_t Output);
```

## Parameters
- `RTCx`: RTC Instance
- `Output`: This parameter can be one of the following values: LL_RTC_ALARM_OUTPUTTYPE_OPENDRAIN LL_RTC_ALARM_OUTPUTTYPE_PUSHPULL

## Returns
None

## Registers it touches
- `RTC_CR` `TAMPALRM_TYPE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
