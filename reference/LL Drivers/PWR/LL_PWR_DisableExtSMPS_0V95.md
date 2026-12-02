---
tags: [reference, function, ll, module-pwr]
status: stub
gen: ffe38882c1e3
---
# LL_PWR_DisableExtSMPS_0V95

**Disable the CFLDO working @ 0.95V**

```c
void LL_PWR_DisableExtSMPS_0V95(void);
```

## Returns
None

## Notes from ST
- When external SMPS is used & CFLDO operating in Range 2, the regulated voltage of the internal CFLDO can be reduced to 0.95V.

## Registers it touches
- [[PWR_CR4.EXT_SMPS_ON]] (`CR4` `EXT_SMPS_ON`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
