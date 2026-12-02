---
tags: [reference, function, hal, module-flash]
status: stub
gen: fa20abf9fd7f
---
# HAL_FLASHEx_OBProgram

**Program Option bytes.**

```c
HAL_StatusTypeDef HAL_FLASHEx_OBProgram(FLASH_OBProgramInitTypeDef *pOBInit);
```

## Parameters
- `pOBInit`: pointer to an FLASH_OBInitStruct structure that contains the configuration information for the programming.

## Returns
HAL Status

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash_ex.c`
