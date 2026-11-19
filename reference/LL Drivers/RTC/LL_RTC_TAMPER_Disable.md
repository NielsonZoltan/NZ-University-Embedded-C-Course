---
tags: [reference, function, ll, module-rtc]
status: stub
gen: be2a733269e0
---
# LL_RTC_TAMPER_Disable

**Clear TAMPx input detection**

```c
void LL_RTC_TAMPER_Disable(TAMP_TypeDef *TAMPx, uint32_t Tamper);
```

## Parameters
- `TAMPx`: TAMP Instance
- `Tamper`: This parameter can be a combination of the following values: LL_RTC_TAMPER_1 LL_RTC_TAMPER_2

## Returns
None

## Registers it touches
- `TAMP_CR1` `TAMP2E`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
