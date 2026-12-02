---
tags: [reference, function, hal, module-flash]
status: stub
gen: b229aa34bd4f
---
# HAL_FLASH_Program_IT

**Program double word or fast program of a row at a specified address with interrupt enabled.**

```c
HAL_StatusTypeDef HAL_FLASH_Program_IT(uint32_t TypeProgram, uint32_t Address, uint64_t Data);
```

## Parameters
- `TypeProgram`: Indicate the way to program at a specified address. This parameter can be a value of @ref FLASH_Type_Program
- `Address`: specifies the address to be programmed.
- `Data`: specifies the data to be programmed This parameter is the data for the double word program and the address where are stored the data for the row fast program

## Returns
HAL Status

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash.c`
