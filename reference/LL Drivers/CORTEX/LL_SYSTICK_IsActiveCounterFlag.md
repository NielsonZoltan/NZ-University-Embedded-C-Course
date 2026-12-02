---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 4e32592e2a2c
---
# LL_SYSTICK_IsActiveCounterFlag

**This function checks if the Systick counter flag is active or not.**

```c
uint32_t LL_SYSTICK_IsActiveCounterFlag(void);
```

## Returns
State of bit (1 or 0).

## Notes from ST
- It can be used in timeout function on application side.

## Registers it touches
- `STK_CTRL` `COUNTFLAG`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
