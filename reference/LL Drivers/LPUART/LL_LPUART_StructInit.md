---
tags: [reference, function, ll, module-lpuart]
status: stub
gen: a82b3e016a42
---
# LL_LPUART_StructInit

**Set each @ref LL_LPUART_InitTypeDef field to default value.**

```c
void LL_LPUART_StructInit(LL_LPUART_InitTypeDef *LPUART_InitStruct);
```

## Parameters
- `LPUART_InitStruct`: pointer to a @ref LL_LPUART_InitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL LPUART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lpuart.c`
