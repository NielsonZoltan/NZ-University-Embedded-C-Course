---
tags: [reference, function, hal, module-tsc]
status: stub
gen: 359054b0b547
---
# HAL_TSC_GroupGetValue

**Get the acquisition measure for a group.**

```c
uint32_t HAL_TSC_GroupGetValue(const TSC_HandleTypeDef *htsc, uint32_t gx_index);
```

## Parameters
- `htsc`: Pointer to a TSC_HandleTypeDef structure that contains the configuration information for the specified TSC.
- `gx_index`: Index of the group

## Returns
Acquisition measure

## Related
- [[HAL TSC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tsc.c`
