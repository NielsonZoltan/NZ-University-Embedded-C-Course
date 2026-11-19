---
tags: [reference, function, ll, module-opamp]
status: stub
gen: aa4d43f0dcb7
---
# LL_OPAMP_SetPGAGain

**Set OPAMP PGA gain.**

```c
void LL_OPAMP_SetPGAGain(OPAMP_TypeDef *OPAMPx, uint32_t PGAGain);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `PGAGain`: This parameter can be one of the following values: LL_OPAMP_PGA_GAIN_2 LL_OPAMP_PGA_GAIN_4 LL_OPAMP_PGA_GAIN_8 LL_OPAMP_PGA_GAIN_16

## Returns
None

## Notes from ST
- Preliminarily, OPAMP must be set in mode PGA using function @ref LL_OPAMP_SetFunctionalMode().

## Registers it touches
- `CSR` `PGGAIN`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
