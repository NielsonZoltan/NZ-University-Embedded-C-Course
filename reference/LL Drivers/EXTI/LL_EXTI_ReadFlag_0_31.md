---
tags: [reference, function, ll, module-exti]
status: stub
gen: 114363bd30ce
---
# LL_EXTI_ReadFlag_0_31

**Read ExtLine Combination Flag for Lines in range 0 to 31**

```c
uint32_t LL_EXTI_ReadFlag_0_31(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be a combination of the following values: LL_EXTI_LINE_0 LL_EXTI_LINE_1 LL_EXTI_LINE_2 LL_EXTI_LINE_3 LL_EXTI_LINE_4 LL_EXTI_LINE_5 LL_EXTI_LINE_6 LL_EXTI_LINE_7 LL_EXTI_LINE_8 LL_EXTI_LINE_9 LL_EXTI_LINE_10 LL_EXTI_LINE_11 LL_EXTI_LINE_12 LL_EXTI_LINE_13 LL_EXTI_LINE_14 LL_EXTI_LINE_15 LL_EXTI_LINE_16 LL_EXTI_LINE_18 LL_EXTI_LINE_19 LL_EXTI_LINE_20 LL_EXTI_LINE_21 LL_EXTI_LINE_22 LL_EXTI_LINE_29 LL_EXTI_LINE_30 LL_EXTI_LINE_31

## Returns
@note This bit is set when the selected edge event arrives on the interrupt

## Notes from ST
- This bit is set when the selected edge event arrives on the interrupt line. This bit is cleared by writing a 1 to the bit.
- Please check each device line mapping for EXTI Line availability

## Registers it touches
- [[EXTI_PR1]] (`PR1` `PIFx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
