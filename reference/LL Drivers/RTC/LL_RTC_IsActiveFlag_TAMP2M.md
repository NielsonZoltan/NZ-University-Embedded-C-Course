---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 4242b129cc63
---
# LL_RTC_IsActiveFlag_TAMP2M

**Get tamper 2 interrupt masked flag.**

```c
uint32_t LL_RTC_IsActiveFlag_TAMP2M(TAMP_TypeDef *TAMPx);
```

## Parameters
- `TAMPx`: TAMP Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `TAMP_MISR` `TAMP2MF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
