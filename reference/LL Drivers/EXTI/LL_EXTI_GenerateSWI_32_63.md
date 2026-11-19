---
tags: [reference, function, ll, module-exti]
status: stub
gen: b196a925b1d1
---
# LL_EXTI_GenerateSWI_32_63

**Generate a software Interrupt Event for Lines in range 32 to 63**

```c
void LL_EXTI_GenerateSWI_32_63(uint32_t ExtiLine);
```

## Parameters
- `ExtiLine`: This parameter can be a combination of the following values: LL_EXTI_LINE_35 LL_EXTI_LINE_36 LL_EXTI_LINE_37 LL_EXTI_LINE_38

## Returns
None

## Notes from ST
- If the interrupt is enabled on this line in the EXTI_IMR2, writing a 1 to this bit when it is at '0' sets the corresponding pending bit in EXTI_PR2 resulting in an interrupt request generation. This bit is cleared by clearing the corresponding bit in the EXTI_PR2 register (by writing a 1 into the bit)

## Registers it touches
- [[EXTI_SWIER2]] (`SWIER2` `SWIx`)

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.h`
