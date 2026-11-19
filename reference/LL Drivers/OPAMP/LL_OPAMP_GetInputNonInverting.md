---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 75cddd08a106
---
# LL_OPAMP_GetInputNonInverting

**Get OPAMP non-inverting input connection.**

```c
uint32_t LL_OPAMP_GetInputNonInverting(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `VPSEL`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
