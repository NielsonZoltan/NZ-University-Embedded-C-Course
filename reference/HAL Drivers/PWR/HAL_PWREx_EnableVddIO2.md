---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 346336d1eeff
---
# HAL_PWREx_EnableVddIO2

**Enable VDDIO2 supply.**

```c
void HAL_PWREx_EnableVddIO2(void);
```

## Returns
None

## Notes from ST
- Remove VDDIO2 electrical and logical isolation, once VDDIO2 supply is present.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
