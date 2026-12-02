---
tags: [reference, function, hal, module-pwr]
status: stub
gen: e94055aee801
---
# HAL_PWR_EnterSTOPMode

**Enter Stop mode**

```c
void HAL_PWR_EnterSTOPMode(uint32_t Regulator, uint8_t STOPEntry);
```

## Parameters
- `Regulator`: : Specifies the regulator state in Stop mode. This parameter can be one of the following values: PWR_MAINREGULATOR_ON Stop 0 mode (main regulator ON) PWR_LOWPOWERREGULATOR_ON Stop 1 mode (low power regulator ON)
- `STOPEntry`: : Specifies Stop 0 or Stop 1 mode is entered with WFI or WFE instruction. This parameter can be one of the following values: PWR_STOPENTRY_WFI Enter Stop 0 or Stop 1 mode with WFI instruction. PWR_STOPENTRY_WFE Enter Stop 0 or Stop 1 mode with WFE instruction.

## Returns
None

## Notes from ST
- This API is named HAL_PWR_EnterSTOPMode to ensure compatibility with legacy code running on devices where only "Stop mode" is mentioned with main or low power regulator ON.
- In Stop mode, all I/O pins keep the same state as in Run mode.
- All clocks in the VCORE domain are stopped; the PLL, the MSI, the HSI and the HSE oscillators are disabled. Some peripherals with the wakeup capability (I2Cx, USARTx and LPUART) can switch on the HSI to receive a frame, and switch off the HSI after receiving the frame if it is not a wakeup frame. In this case, the HSI clock is propagated only to the peripheral requesting it. SRAM1, SRAM2 and register contents are preserved. The BOR is available. The voltage regulator can be configured either in normal (Stop 0) or low-power mode (Stop 1).
- When exiting Stop 0 or Stop 1 mode by issuing an interrupt or a wakeup event, the HSI RC oscillator is selected as system clock if STOPWUCK bit in RCC_CFGR register is set; the MSI oscillator is selected if STOPWUCK is cleared.
- When the voltage regulator operates in low power mode (Stop 1), an additional startup delay is incurred when waking up. By keeping the internal regulator ON during Stop mode (Stop 0), the consumption is higher although the startup time is reduced.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
