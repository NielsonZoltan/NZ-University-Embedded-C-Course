---
tags: [reference, function, ll, module-rtc]
status: stub
gen: a03d6c15d43c
---
# LL_RTC_DATE_SetYear

**Set Year in BCD format**

```c
void LL_RTC_DATE_SetYear(RTC_TypeDef *RTCx, uint32_t Year);
```

## Parameters
- `RTCx`: RTC Instance
- `Year`: Value between Min_Data=0x00 and Max_Data=0x99

## Returns
None

## Notes from ST
- helper macro __LL_RTC_CONVERT_BIN2BCD is available to convert Year from binary to BCD format

## Registers it touches
- `RTC_DR` `YU`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
