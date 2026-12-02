---
tags: [reference, function, ll, module-exti]
status: stub
gen: 5f550b1d84cc
---
# LL_EXTI_Init

**Initialize the EXTI registers according to the specified parameters in EXTI_InitStruct.**

```c
uint32_t LL_EXTI_Init(LL_EXTI_InitTypeDef *EXTI_InitStruct);
```

## Parameters
- `EXTI_InitStruct`: pointer to a @ref LL_EXTI_InitTypeDef structure.

## Returns
An ErrorStatus enumeration value: - 0x00: EXTI registers are initialized - any other value : wrong configuration

## Related
- [[LL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_exti.c`
