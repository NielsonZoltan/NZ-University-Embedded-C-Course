---
tags: [reference, function, ll, module-tim]
status: stub
gen: 1b5ce91d651f
---
# LL_TIM_SetEncoderMode

**Set the encoder interface mode.**

```c
void LL_TIM_SetEncoderMode(TIM_TypeDef *TIMx, uint32_t EncoderMode);
```

## Parameters
- `TIMx`: Timer instance
- `EncoderMode`: This parameter can be one of the following values: LL_TIM_ENCODERMODE_X2_TI1 LL_TIM_ENCODERMODE_X2_TI2 LL_TIM_ENCODERMODE_X4_TI12

## Returns
None

## Notes from ST
- Macro IS_TIM_ENCODER_INTERFACE_INSTANCE(TIMx) can be used to check whether or not a timer instance supports the encoder mode.

## Registers it touches
- [[TIM1_SMCR.SMS]] (`SMCR` `SMS`)

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.h`
