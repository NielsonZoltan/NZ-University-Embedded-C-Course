---
tags: [reference, function, ll, module-opamp]
status: stub
gen: b20f6ca84a8c
---
# LL_OPAMP_GetTrimmingMode

**Get OPAMP trimming mode.**

```c
uint32_t LL_OPAMP_GetTrimmingMode(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- `CSR` `USERTRIM`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
