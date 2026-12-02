---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 9ac93b95d128
---
# LL_RTC_TAMPER_SetSamplingFreq

**Set Tamper sampling frequency**

```c
void LL_RTC_TAMPER_SetSamplingFreq(TAMP_TypeDef *TAMPx, uint32_t SamplingFreq);
```

## Parameters
- `TAMPx`: TAMP Instance
- `SamplingFreq`: This parameter can be one of the following values: LL_RTC_TAMPER_SAMPLFREQDIV_32768 LL_RTC_TAMPER_SAMPLFREQDIV_16384 LL_RTC_TAMPER_SAMPLFREQDIV_8192 LL_RTC_TAMPER_SAMPLFREQDIV_4096 LL_RTC_TAMPER_SAMPLFREQDIV_2048 LL_RTC_TAMPER_SAMPLFREQDIV_1024 LL_RTC_TAMPER_SAMPLFREQDIV_512 LL_RTC_TAMPER_SAMPLFREQDIV_256

## Returns
None

## Registers it touches
- `TAMP_FLTCR` `TAMPFREQ`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
