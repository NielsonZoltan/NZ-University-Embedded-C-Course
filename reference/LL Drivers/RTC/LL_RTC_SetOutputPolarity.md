---
tags: [reference, function, ll, module-rtc]
status: stub
gen: d7b3a67c2f34
---
# LL_RTC_SetOutputPolarity

**Set Output polarity (pin is low when ALRAF/ALRBF/WUTF is asserted)**

```c
void LL_RTC_SetOutputPolarity(RTC_TypeDef *RTCx, uint32_t Polarity);
```

## Parameters
- `RTCx`: RTC Instance
- `Polarity`: This parameter can be one of the following values: LL_RTC_OUTPUTPOLARITY_PIN_HIGH LL_RTC_OUTPUTPOLARITY_PIN_LOW

## Returns
None

## Notes from ST
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.

## Registers it touches
- `RTC_CR` `POL`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
