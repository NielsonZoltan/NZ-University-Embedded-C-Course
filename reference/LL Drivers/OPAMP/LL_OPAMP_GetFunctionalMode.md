---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 84365c57c8d2
---
# LL_OPAMP_GetFunctionalMode

**Get OPAMP functional mode from setting of internal connections. OPAMP operation in standalone, follower, ...**

```c
uint32_t LL_OPAMP_GetFunctionalMode(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `OPAMODE`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
