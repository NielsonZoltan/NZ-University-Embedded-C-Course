---
tags: [reference, function, hal, module-pwr]
status: stub
gen: af71d49b8a97
---
# HAL_PWR_EnableBkUpAccess

**Enable access to the backup domain (RTC registers, RTC backup data registers).**

```c
void HAL_PWR_EnableBkUpAccess(void);
```

## Returns
None

## Notes from ST
- After reset, the backup domain is protected against possible unwanted write accesses.
- RTCSEL that sets the RTC clock source selection is in the RTC back-up domain. In order to set or modify the RTC clock, the backup domain access must be disabled.
- LSEON bit that switches on and off the LSE crystal belongs as well to the back-up domain.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
