---
tags: [reference, function, ll, module-opamp]
status: stub
gen: c25d3d921af6
---
# LL_OPAMP_GetInputInverting

**Get OPAMP inverting input connection.**

```c
uint32_t LL_OPAMP_GetInputInverting(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `VMSEL`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
