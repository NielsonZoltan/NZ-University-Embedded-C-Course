---
tags: [reference, function, ll, module-exti]
status: stub
gen: db8a46deba47
---
# LL_EXTI_IsEnabledFallingTrig_32_63

**Check if falling edge trigger is enabled for Lines in range 32 to 63**

```c
uint32_t LL_EXTI_IsEnabledFallingTrig_32_63(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be a combination of the following values: LL_EXTI_LINE_35 LL_EXTI_LINE_36 LL_EXTI_LINE_37 LL_EXTI_LINE_38

## Returns
State of bit (1 or 0).

## Registers it touches
- [[EXTI_FTSR2]] (`FTSR2` `FTx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
