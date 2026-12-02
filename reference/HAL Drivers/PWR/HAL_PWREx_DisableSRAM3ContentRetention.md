---
tags: [reference, function, hal, module-pwr]
status: stub
gen: bd61e00b983b
---
# HAL_PWREx_DisableSRAM3ContentRetention

**Disable SRAM3 content retention in Stop 2 mode.**

```c
void HAL_PWREx_DisableSRAM3ContentRetention(void);
```

## Returns
None

## Notes from ST
- When RRSTP bit is reset, SRAM3 is powered off in Stop 2 mode and its content is lost.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
