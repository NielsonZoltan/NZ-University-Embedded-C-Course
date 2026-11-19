---
tags: [reference, function, ll, module-exti]
status: stub
gen: a00362a27dd0
---
# LL_EXTI_IsEnabledEvent_32_63

**Indicate if ExtiLine Event request is enabled for Lines in range 32 to 63**

```c
uint32_t LL_EXTI_IsEnabledEvent_32_63(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be a combination of the following values: LL_EXTI_LINE_32 LL_EXTI_LINE_33 LL_EXTI_LINE_34(*) LL_EXTI_LINE_35 LL_EXTI_LINE_36 LL_EXTI_LINE_37 LL_EXTI_LINE_38 LL_EXTI_LINE_39(*) LL_EXTI_LINE_40(*) LL_EXTI_LINE_ALL_32_63

## Returns
State of bit (1 or 0).

## Notes from ST
- (*): Available in some devices

## Registers it touches
- [[EXTI_EMR2]] (`EMR2` `EMx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
