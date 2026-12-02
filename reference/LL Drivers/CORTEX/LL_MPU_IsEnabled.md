---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 65d881d420a3
---
# LL_MPU_IsEnabled

**Check if MPU is enabled or not**

```c
uint32_t LL_MPU_IsEnabled(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `MPU_CTRL` `ENABLE`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
