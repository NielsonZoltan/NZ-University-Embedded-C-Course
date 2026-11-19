---
tags: [reference, function, hal, module-core]
status: stub
gen: 5b72777821c5
---
# HAL_Delay

**This function provides minimum delay (in milliseconds) based on variable incremented.**

```c
void HAL_Delay(uint32_t Delay);
```

## Parameters
- `Delay`: specifies the delay time length, in milliseconds.

## Returns
None

## Notes from ST
- In the default implementation , SysTick timer is the source of time base. It is used to generate interrupts at regular time intervals where uwTick is incremented.
- This function is declared as __weak to be overwritten in case of other implementations in user file.

## Related
- [[HAL core Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal.c`
