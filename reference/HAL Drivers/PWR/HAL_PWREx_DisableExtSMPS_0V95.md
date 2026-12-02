---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 7ad911018293
---
# HAL_PWREx_DisableExtSMPS_0V95

**Disable the CFLDO working @ 0.95V**

```c
void HAL_PWREx_DisableExtSMPS_0V95(void);
```

## Returns
None

## Notes from ST
- Before SMPS is switched off, the regulated voltage of the internal CFLDO shall be set to 1.00V. 1.00V. is also default operating Range 2 voltage.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
