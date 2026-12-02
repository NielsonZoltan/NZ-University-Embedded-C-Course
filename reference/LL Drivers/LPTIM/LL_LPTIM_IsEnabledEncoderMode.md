---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 433ee8b48c6b
---
# LL_LPTIM_IsEnabledEncoderMode

**Indicates whether the LPTIM operates in encoder mode.**

```c
uint32_t LL_LPTIM_IsEnabledEncoderMode(const LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[LPTIM1_CFGR.ENC]] (`CFGR` `ENC`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
