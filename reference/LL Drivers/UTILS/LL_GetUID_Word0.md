---
tags: [reference, function, ll, module-utils]
status: stub
gen: 2a8c3d0beee4
---
# LL_GetUID_Word0

**Get Word0 of the unique device identifier (UID based on 96 bits)**

```c
uint32_t LL_GetUID_Word0(void);
```

## Returns
UID[31:0]: X and Y coordinates on the wafer expressed in BCD format

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.h`
