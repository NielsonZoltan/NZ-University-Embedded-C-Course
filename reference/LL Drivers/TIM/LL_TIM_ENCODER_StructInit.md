---
tags: [reference, function, ll, module-tim]
status: stub
gen: 3bf4e4d377ee
---
# LL_TIM_ENCODER_StructInit

**Fills each TIM_EncoderInitStruct field with its default value**

```c
void LL_TIM_ENCODER_StructInit(LL_TIM_ENCODER_InitTypeDef *TIM_EncoderInitStruct);
```

## Parameters
- `TIM_EncoderInitStruct`: pointer to a @ref LL_TIM_ENCODER_InitTypeDef structure (encoder interface configuration data structure)

## Returns
None

## Related
- [[LL TIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_tim.c`
