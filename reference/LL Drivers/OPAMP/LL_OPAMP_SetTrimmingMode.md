---
tags: [reference, function, ll, module-opamp]
status: stub
gen: c85741d14ecd
---
# LL_OPAMP_SetTrimmingMode

**Set OPAMP trimming mode.**

```c
void LL_OPAMP_SetTrimmingMode(OPAMP_TypeDef *OPAMPx, uint32_t TrimmingMode);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `TrimmingMode`: This parameter can be one of the following values: LL_OPAMP_TRIMMING_FACTORY LL_OPAMP_TRIMMING_USER

## Returns
None

## Registers it touches
- `CSR` `USERTRIM`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
