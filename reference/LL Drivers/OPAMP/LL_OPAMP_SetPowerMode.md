---
tags: [reference, function, ll, module-opamp]
status: stub
gen: b8a1651c8bf1
---
# LL_OPAMP_SetPowerMode

**Set OPAMP power mode.**

```c
void LL_OPAMP_SetPowerMode(OPAMP_TypeDef *OPAMPx, uint32_t PowerMode);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `PowerMode`: This parameter can be one of the following values: LL_OPAMP_POWERMODE_NORMALPOWER LL_OPAMP_POWERMODE_LOWPOWER

## Returns
None

## Notes from ST
- The OPAMP must be disabled to change this configuration.

## Registers it touches
- `CSR` `OPALPM`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
