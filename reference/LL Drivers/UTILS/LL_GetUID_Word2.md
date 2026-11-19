---
tags: [reference, function, ll, module-utils]
status: stub
gen: 2628cc385b11
---
# LL_GetUID_Word2

**Get Word2 of the unique device identifier (UID based on 96 bits)**

```c
uint32_t LL_GetUID_Word2(void);
```

## Returns
UID[95:64]: Lot number (ASCII encoded) - LOT_NUM[55:24]

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.h`
