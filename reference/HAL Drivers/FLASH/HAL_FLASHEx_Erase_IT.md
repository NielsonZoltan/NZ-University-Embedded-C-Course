---
tags: [reference, function, hal, module-flash]
status: stub
gen: 8a9198775259
---
# HAL_FLASHEx_Erase_IT

**Perform a mass erase or erase the specified FLASH memory pages with interrupt enabled.**

```c
HAL_StatusTypeDef HAL_FLASHEx_Erase_IT(FLASH_EraseInitTypeDef *pEraseInit);
```

## Parameters
- `pEraseInit`: pointer to an FLASH_EraseInitTypeDef structure that contains the configuration information for the erasing.

## Returns
HAL Status

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash_ex.c`
