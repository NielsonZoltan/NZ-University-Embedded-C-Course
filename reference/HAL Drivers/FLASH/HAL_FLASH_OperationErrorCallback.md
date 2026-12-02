---
tags: [reference, function, hal, module-flash]
status: stub
gen: 279ef0332b63
---
# HAL_FLASH_OperationErrorCallback

**FLASH operation error interrupt callback.**

```c
void HAL_FLASH_OperationErrorCallback(uint32_t ReturnValue);
```

## Parameters
- `ReturnValue`: The value saved in this parameter depends on the ongoing procedure Mass Erase: Bank number which has been requested to erase Page Erase: Page number which returned an error Program: Address which was selected for data program

## Returns
None

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash.c`
