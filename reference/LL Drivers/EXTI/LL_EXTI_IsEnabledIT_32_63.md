---
tags: [reference, function, ll, module-exti]
status: stub
gen: 0c97da9258a5
---
# LL_EXTI_IsEnabledIT_32_63

**Indicate if ExtiLine Interrupt request is enabled for Lines in range 32 to 63**

```c
uint32_t LL_EXTI_IsEnabledIT_32_63(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be one of the following values: LL_EXTI_LINE_32 LL_EXTI_LINE_33 LL_EXTI_LINE_34(*) LL_EXTI_LINE_35 LL_EXTI_LINE_36 LL_EXTI_LINE_37 LL_EXTI_LINE_38 LL_EXTI_LINE_39(*) LL_EXTI_LINE_40(*) LL_EXTI_LINE_ALL_32_63

## Returns
State of bit (1 or 0).

## Notes from ST
- The reset value for the direct lines (lines from 32 to 34, line 39) is set to 1 in order to enable the interrupt by default. Bits are set automatically at Power on.
- (*): Available in some devices

## Registers it touches
- [[EXTI_IMR2]] (`IMR2` `IMx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
