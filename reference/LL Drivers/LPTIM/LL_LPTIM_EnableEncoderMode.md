---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 353f3766dcbf
---
# LL_LPTIM_EnableEncoderMode

**Enable the encoder mode**

```c
void LL_LPTIM_EnableEncoderMode(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.
- In this mode the LPTIM instance must be clocked by an internal clock source. Also, the prescaler division ratio must be equal to 1.
- LPTIM instance must be configured in continuous mode prior enabling the encoder mode.

## Registers it touches
- [[LPTIM1_CFGR.ENC]] (`CFGR` `ENC`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
