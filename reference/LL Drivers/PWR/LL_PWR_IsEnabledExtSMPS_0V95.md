---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 21cddd8ac8b1
---
# LL_PWR_IsEnabledExtSMPS_0V95

**Check if CFLDO is working @ 0.95V**

```c
uint32_t LL_PWR_IsEnabledExtSMPS_0V95(void);
```

## Returns
State of bit (1 or 0).

## Notes from ST
- When external SMPS is used & CFLDO operating in Range 2, the regulated voltage of the internal CFLDO can be reduced to 0.95V.

## Registers it touches
- [[PWR_CR4.EXT_SMPS_ON]] (`CR4` `EXT_SMPS_ON`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
