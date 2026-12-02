---
tags: [reference, function, ll, module-opamp]
status: stub
gen: ddcbabeaffb0
---
# LL_OPAMP_GetCommonPowerRange

**Get OPAMP power range.**

```c
uint32_t LL_OPAMP_GetCommonPowerRange(OPAMP_Common_TypeDef *OPAMPxy_COMMON);
```

## Parameters
- `OPAMPxy_COMMON`: OPAMP common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_OPAMP_COMMON_INSTANCE() )

## Returns
Returned value can be one of the following values:

## Notes from ST
- The OPAMP power range applies to several OPAMP instances (if several OPAMP instances available on the selected device).

## Registers it touches
- `CSR` `OPARANGE`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
