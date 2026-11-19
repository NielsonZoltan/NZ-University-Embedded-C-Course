---
tags: [reference, function, hal, module-flash]
status: stub
gen: 706653566aa2
---
# HAL_FLASHEx_OBGetConfig

**Get the Option bytes configuration.**

```c
void HAL_FLASHEx_OBGetConfig(FLASH_OBProgramInitTypeDef *pOBInit);
```

## Parameters
- `pOBInit`: pointer to an FLASH_OBInitStruct structure that contains the configuration information.

## Returns
None

## Notes from ST
- The fields pOBInit->WRPArea and pOBInit->PCROPConfig should indicate which area is requested for the WRP and PCROP, else no information will be returned

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash_ex.c`
