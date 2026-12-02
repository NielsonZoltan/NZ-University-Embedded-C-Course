---
tags: [reference, function, hal, module-exti]
status: stub
gen: 279be38eed33
---
# HAL_EXTI_GenerateSWI

**Generate a software interrupt for a dedicated line.**

```c
void HAL_EXTI_GenerateSWI(EXTI_HandleTypeDef *hexti);
```

## Parameters
- `hexti`: Exti handle.

## Returns
None.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
