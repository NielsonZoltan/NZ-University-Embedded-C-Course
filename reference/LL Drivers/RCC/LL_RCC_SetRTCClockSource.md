---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 7c1ba64108ae
---
# LL_RCC_SetRTCClockSource

**Set RTC Clock Source**

```c
void LL_RCC_SetRTCClockSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_RCC_RTC_CLKSOURCE_NONE LL_RCC_RTC_CLKSOURCE_LSE LL_RCC_RTC_CLKSOURCE_LSI LL_RCC_RTC_CLKSOURCE_HSE_DIV32

## Returns
None

## Notes from ST
- Once the RTC clock source has been selected, it cannot be changed anymore unless the Backup domain is reset, or unless a failure is detected on LSE (LSECSSD is set). The BDRST bit can be used to reset them.

## Registers it touches
- [[RCC_BDCR.RTCSEL]] (`BDCR` `RTCSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
