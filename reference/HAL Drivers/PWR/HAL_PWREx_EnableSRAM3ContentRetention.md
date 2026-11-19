---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 903ac6a5a449
---
# HAL_PWREx_EnableSRAM3ContentRetention

**Enable SRAM3 content retention in Stop 2 mode.**

```c
void HAL_PWREx_EnableSRAM3ContentRetention(void);
```

## Returns
None

## Notes from ST
- When RRSTP bit is set, SRAM3 is powered by the low-power regulator in Stop 2 mode and its content is kept.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
