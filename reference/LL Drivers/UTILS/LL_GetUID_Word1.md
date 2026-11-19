---
tags: [reference, function, ll, module-utils]
status: stub
gen: 5a7f4662e228
---
# LL_GetUID_Word1

**Get Word1 of the unique device identifier (UID based on 96 bits)**

```c
uint32_t LL_GetUID_Word1(void);
```

## Returns
UID[63:32]: Wafer number (UID[39:32]) & LOT_NUM[23:0] (UID[63:40])

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.h`
