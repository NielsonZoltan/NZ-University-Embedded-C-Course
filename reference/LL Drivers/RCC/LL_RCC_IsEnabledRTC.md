---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c3f8ca31f16d
---
# LL_RCC_IsEnabledRTC

**Check if RTC has been enabled or not**

```c
uint32_t LL_RCC_IsEnabledRTC(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RCC_BDCR.RTCEN]] (`BDCR` `RTCEN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
