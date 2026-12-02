---
tags: [reference, function, ll, module-opamp]
status: stub
gen: fd41a87d3a3f
---
# LL_OPAMP_IsEnabled

**Get OPAMP instance enable state (0: OPAMP is disabled, 1: OPAMP is enabled)**

```c
uint32_t LL_OPAMP_IsEnabled(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
State of bit (1 or 0).

## Registers it touches
- `CSR` `OPAMPXEN`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
