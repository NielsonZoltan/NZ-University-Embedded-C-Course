---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 66d7b27a630a
---
# LL_RTC_TIME_Synchronize

**Synchronize to a remote clock with a high degree of precision.**

```c
void LL_RTC_TIME_Synchronize(RTC_TypeDef *RTCx, uint32_t ShiftSecond, uint32_t Fraction);
```

## Parameters
- `RTCx`: RTC Instance
- `ShiftSecond`: This parameter can be one of the following values: LL_RTC_SHIFT_SECOND_DELAY LL_RTC_SHIFT_SECOND_ADVANCE
- `Fraction`: Number of Seconds Fractions (any value from 0 to 0x7FFF)

## Returns
None

## Notes from ST
- This operation effectively subtracts from (delays) or advance the clock of a fraction of a second.
- Bit is write-protected. @ref LL_RTC_DisableWriteProtection function should be called before.
- When REFCKON is set, firmware must not write to Shift control register.

## Registers it touches
- `RTC_SHIFTR` `SUBFS`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
