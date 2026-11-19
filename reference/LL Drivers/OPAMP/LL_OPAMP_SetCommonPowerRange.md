---
tags: [reference, function, ll, module-opamp]
status: stub
gen: cd7973eef31e
---
# LL_OPAMP_SetCommonPowerRange

**Set OPAMP power range.**

```c
void LL_OPAMP_SetCommonPowerRange(OPAMP_Common_TypeDef *OPAMPxy_COMMON, uint32_t PowerRange);
```

## Parameters
- `OPAMPxy_COMMON`: OPAMP common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_OPAMP_COMMON_INSTANCE() )
- `PowerRange`: This parameter can be one of the following values: LL_OPAMP_POWERSUPPLY_RANGE_LOW LL_OPAMP_POWERSUPPLY_RANGE_HIGH

## Returns
None

## Notes from ST
- The OPAMP power range applies to several OPAMP instances (if several OPAMP instances available on the selected device).
- On this STM32 series, setting of this feature is conditioned to OPAMP state: All OPAMP instances of the OPAMP common group must be disabled. This check can be done with function @ref LL_OPAMP_IsEnabled() for each OPAMP instance or by using helper macro

## Registers it touches
- `CSR` `OPARANGE`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
