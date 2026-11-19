---
tags: [reference, function, hal, module-pwr]
status: stub
gen: d68411b4efdd
---
# HAL_PWREx_DisableLowPowerRunMode

**Exit Low-power Run mode.**

```c
HAL_StatusTypeDef HAL_PWREx_DisableLowPowerRunMode(void);
```

## Returns
HAL Status

## Notes from ST
- Before HAL_PWREx_DisableLowPowerRunMode() completion, the function checks that REGLPF has been properly reset (otherwise, HAL_PWREx_DisableLowPowerRunMode returns HAL_TIMEOUT status). The system clock frequency can then be increased above 2 MHz.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
