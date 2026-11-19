---
tags: [reference, function, ll, module-exti]
status: stub
gen: 1bcdf5739050
---
# LL_EXTI_DisableIT_0_31

**Disable ExtiLine Interrupt request for Lines in range 0 to 31**

```c
void LL_EXTI_DisableIT_0_31(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be one of the following values: LL_EXTI_LINE_0 LL_EXTI_LINE_1 LL_EXTI_LINE_2 LL_EXTI_LINE_3 LL_EXTI_LINE_4 LL_EXTI_LINE_5 LL_EXTI_LINE_6 LL_EXTI_LINE_7 LL_EXTI_LINE_8 LL_EXTI_LINE_9 LL_EXTI_LINE_10 LL_EXTI_LINE_11 LL_EXTI_LINE_12 LL_EXTI_LINE_13 LL_EXTI_LINE_14 LL_EXTI_LINE_15 LL_EXTI_LINE_16 LL_EXTI_LINE_17 LL_EXTI_LINE_18 LL_EXTI_LINE_19 LL_EXTI_LINE_20 LL_EXTI_LINE_21 LL_EXTI_LINE_22 LL_EXTI_LINE_23 LL_EXTI_LINE_24 LL_EXTI_LINE_25 LL_EXTI_LINE_26 LL_EXTI_LINE_27 LL_EXTI_LINE_28 LL_EXTI_LINE_29 LL_EXTI_LINE_30 LL_EXTI_LINE_31 LL_EXTI_LINE_ALL_0_31

## Returns
None

## Notes from ST
- The reset value for the direct or internal lines (see RM) is set to 1 in order to enable the interrupt by default. Bits are set automatically at Power on.
- Please check each device line mapping for EXTI Line availability

## Registers it touches
- [[EXTI_IMR1]] (`IMR1` `IMx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
