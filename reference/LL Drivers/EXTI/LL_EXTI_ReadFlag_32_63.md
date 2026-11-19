---
tags: [reference, function, ll, module-exti]
status: stub
gen: 8a4fd619e65f
---
# LL_EXTI_ReadFlag_32_63

**Read ExtLine Combination Flag for Lines in range 32 to 63**

```c
uint32_t LL_EXTI_ReadFlag_32_63(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be a combination of the following values: LL_EXTI_LINE_35 LL_EXTI_LINE_36 LL_EXTI_LINE_37 LL_EXTI_LINE_38

## Returns
@note This bit is set when the selected edge event arrives on the interrupt

## Notes from ST
- This bit is set when the selected edge event arrives on the interrupt line. This bit is cleared by writing a 1 to the bit.

## Registers it touches
- [[EXTI_PR2]] (`PR2` `PIFx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
