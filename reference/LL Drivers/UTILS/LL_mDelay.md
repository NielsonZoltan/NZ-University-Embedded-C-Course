---
tags: [reference, function, ll, module-utils]
status: stub
gen: 874697c3279a
---
# LL_mDelay

**This function provides accurate delay (in milliseconds) based on SysTick counter flag**

```c
void LL_mDelay(uint32_t Delay);
```

## Parameters
- `Delay`: specifies the delay time length, in milliseconds.

## Returns
None

## Notes from ST
- When a RTOS is used, it is recommended to avoid using blocking delay and use rather osDelay service.
- To respect 1ms timebase, user should call @ref LL_Init1msTick function which will configure Systick to 1ms

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.c`
