---
tags: [reference, function, hal, module-pcd]
status: stub
gen: f1805de4e11d
---
# HAL_PCD_ISOOUTIncompleteCallback

**Incomplete ISO OUT callback.**

```c
void HAL_PCD_ISOOUTIncompleteCallback(PCD_HandleTypeDef *hpcd, uint8_t epnum);
```

## Parameters
- `hpcd`: PCD handle
- `epnum`: endpoint number

## Returns
None

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
