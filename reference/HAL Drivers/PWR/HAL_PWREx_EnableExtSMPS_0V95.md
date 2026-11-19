---
tags: [reference, function, hal, module-pwr]
status: stub
gen: caa12a8ec470
---
# HAL_PWREx_EnableExtSMPS_0V95

**Enable the CFLDO working @ 0.95V.**

```c
void HAL_PWREx_EnableExtSMPS_0V95(void);
```

## Returns
None

## Notes from ST
- When external SMPS is used & CFLDO operating in Range 2, the regulated voltage of the internal CFLDO can be reduced to 0.95V.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
