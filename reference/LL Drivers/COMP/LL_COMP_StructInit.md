---
tags: [reference, function, ll, module-comp]
status: stub
gen: 1dc2fdfbdc88
---
# LL_COMP_StructInit

**Set each @ref LL_COMP_InitTypeDef field to default value.**

```c
void LL_COMP_StructInit(LL_COMP_InitTypeDef *COMP_InitStruct);
```

## Parameters
- `COMP_InitStruct`: Pointer to a @ref LL_COMP_InitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.c`
