---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 4b25a0cf53a4
---
# LL_LPTIM_SetEncoderMode

**Configure the encoder mode.**

```c
void LL_LPTIM_SetEncoderMode(LPTIM_TypeDef *LPTIMx, uint32_t EncoderMode);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `EncoderMode`: This parameter can be one of the following values: LL_LPTIM_ENCODER_MODE_RISING LL_LPTIM_ENCODER_MODE_FALLING LL_LPTIM_ENCODER_MODE_RISING_FALLING

## Returns
None

## Notes from ST
- This function must be called when the LPTIM instance is disabled.

## Registers it touches
- [[LPTIM1_CFGR.CKPOL]] (`CFGR` `CKPOL`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
