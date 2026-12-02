---
tags: [reference, index, hal, module-flash]
status: stub
gen: a8a09f483833
---
# HAL FLASH Driver

ST's high-level **HAL** driver for FLASH. Source files: `stm32l4xx_hal_flash*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_FLASHEx_ConfigLVEPin]] | Configuration of the LVE pin of the Flash (managed by power controller or forced to low in order to use an external SMPS) |
| [[HAL_FLASHEx_Erase]] | Perform a mass erase or erase the specified FLASH memory pages. |
| [[HAL_FLASHEx_Erase_IT]] | Perform a mass erase or erase the specified FLASH memory pages with interrupt enabled. |
| [[HAL_FLASHEx_OBGetConfig]] | Get the Option bytes configuration. |
| [[HAL_FLASHEx_OBProgram]] | Program Option bytes. |
| [[HAL_FLASH_EndOfOperationCallback]] | FLASH end of operation interrupt callback. |
| [[HAL_FLASH_GetError]] | Get the specific FLASH error flag. |
| [[HAL_FLASH_IRQHandler]] | Handle FLASH interrupt request. |
| [[HAL_FLASH_Lock]] | Lock the FLASH control register access. |
| [[HAL_FLASH_OB_Launch]] | Launch the option byte loading. |
| [[HAL_FLASH_OB_Lock]] | Lock the FLASH Option Bytes Registers access. |
| [[HAL_FLASH_OB_Unlock]] | Unlock the FLASH Option Bytes Registers access. |
| [[HAL_FLASH_OperationErrorCallback]] | FLASH operation error interrupt callback. |
| [[HAL_FLASH_Program]] | Program double word or fast program of a row at a specified address. |
| [[HAL_FLASH_Program_IT]] | Program double word or fast program of a row at a specified address with interrupt enabled. |
| [[HAL_FLASH_Unlock]] | Unlock the FLASH control register access. |

## Related
- [[Flash Memory Interface]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
