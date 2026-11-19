---
tags: [reference, function, ll, module-exti]
status: stub
gen: 34471d4ee210
---
# LL_EXTI_DisableRisingTrig_32_63

**Disable ExtiLine Rising Edge Trigger for Lines in range 32 to 63**

```c
void LL_EXTI_DisableRisingTrig_32_63(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be a combination of the following values: LL_EXTI_LINE_35 LL_EXTI_LINE_36 LL_EXTI_LINE_37 LL_EXTI_LINE_38

## Returns
None

## Notes from ST
- The configurable wakeup lines are edge-triggered. No glitch must be generated on these lines. If a rising edge on a configurable interrupt line occurs during a write operation in the EXTI_RTSR register, the pending bit is not set. Rising and falling edge triggers can be set for the same interrupt line. In this case, both generate a trigger condition.

## Registers it touches
- [[EXTI_RTSR2]] (`RTSR2` `RTx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
