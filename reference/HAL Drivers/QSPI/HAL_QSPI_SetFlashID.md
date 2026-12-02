---
tags: [reference, function, hal, module-qspi]
status: stub
gen: 5e025488797b
---
# HAL_QSPI_SetFlashID

**Set FlashID.**

```c
HAL_StatusTypeDef HAL_QSPI_SetFlashID(QSPI_HandleTypeDef *hqspi, uint32_t FlashID);
```

## Parameters
- `hqspi`: QSPI handle.
- `FlashID`: Index of the flash memory to be accessed. This parameter can be a value of @ref QSPI_Flash_Select.

## Returns
HAL status

## Notes from ST
- The FlashID is ignored when dual flash mode is enabled.

## Related
- [[HAL QSPI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_qspi.c`
