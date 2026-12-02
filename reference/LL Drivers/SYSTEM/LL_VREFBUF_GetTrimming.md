---
tags: [reference, function, ll, module-system]
status: stub
gen: 75699ce4950b
---
# LL_VREFBUF_GetTrimming

**Get the trimming code for VREFBUF calibration**

```c
uint32_t LL_VREFBUF_GetTrimming(void);
```

## Returns
Between 0 and 0x3F

## Registers it touches
- `VREFBUF_CCR` `TRIM`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
