---
tags: [reference, function, ll, module-cortex]
status: stub
gen: b4ae0463164a
---
# LL_SYSTICK_IsEnabledIT

**Checks if the SYSTICK interrupt is enabled or disabled.**

```c
uint32_t LL_SYSTICK_IsEnabledIT(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `STK_CTRL` `TICKINT`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
