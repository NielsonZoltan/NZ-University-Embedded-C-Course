---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 0c1eea939ba1
---
# LL_LPTIM_DisableEncoderMode

**Disable the encoder mode**

```c
void LL_LPTIM_DisableEncoderMode(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.

## Registers it touches
- [[LPTIM1_CFGR.ENC]] (`CFGR` `ENC`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
