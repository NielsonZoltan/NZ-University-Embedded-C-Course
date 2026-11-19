---
tags: [reference, function, hal, module-flash]
status: stub
gen: baa44993d552
---
# HAL_FLASHEx_Erase

**Perform a mass erase or erase the specified FLASH memory pages.**

```c
HAL_StatusTypeDef HAL_FLASHEx_Erase(FLASH_EraseInitTypeDef *pEraseInit, uint32_t *PageError);
```

## Returns
HAL Status

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash_ex.c`
