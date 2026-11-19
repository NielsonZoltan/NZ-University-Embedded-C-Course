---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 0b4f6cad018c
---
# HAL_PWREx_EnterSHUTDOWNMode

**Enter Shutdown mode.**

```c
void HAL_PWREx_EnterSHUTDOWNMode(void);
```

## Returns
None

## Notes from ST
- In Shutdown mode, the PLL, the HSI, the MSI, the LSI and the HSE oscillators are switched off. The voltage regulator is disabled and Vcore domain is powered off. SRAM1, SRAM2 and registers contents are lost except for registers in the Backup domain. The BOR is not available.
- The I/Os can be configured either with a pull-up or pull-down or can be kept in analog state.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
