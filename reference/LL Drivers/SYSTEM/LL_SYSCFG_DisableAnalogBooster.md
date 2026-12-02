---
tags: [reference, function, ll, module-system]
status: stub
gen: ed5b86f1be59
---
# LL_SYSCFG_DisableAnalogBooster

**Disable I/O analog switch voltage booster.**

```c
void LL_SYSCFG_DisableAnalogBooster(void);
```

## Returns
None

## Notes from ST
- When voltage booster is enabled, I/O analog switches are supplied by a dedicated voltage booster, from VDD power domain. This is the recommended configuration with low VDDA voltage operation.
- The I/O analog switch voltage booster is relevant for peripherals using I/O in analog input: ADC, COMP, OPAMP. However, COMP and OPAMP inputs have a high impedance and voltage booster do not impact performance significantly. Therefore, the voltage booster is mainly intended for usage with ADC.

## Registers it touches
- `SYSCFG_CFGR1` `BOOSTEN`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
