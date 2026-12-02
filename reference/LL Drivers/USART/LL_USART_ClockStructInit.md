---
tags: [reference, function, ll, module-usart]
status: stub
gen: c40688c7ca57
---
# LL_USART_ClockStructInit

**Set each field of a @ref LL_USART_ClockInitTypeDef type structure to default value.**

```c
void LL_USART_ClockStructInit(LL_USART_ClockInitTypeDef *USART_ClockInitStruct);
```

## Parameters
- `USART_ClockInitStruct`: pointer to a @ref LL_USART_ClockInitTypeDef structure whose fields will be set to default values.

## Returns
None

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.c`
