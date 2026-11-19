---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 78d34f609325
---
# LL_OPAMP_GetPowerMode

**Get OPAMP power mode.**

```c
uint32_t LL_OPAMP_GetPowerMode(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `OPALPM`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
