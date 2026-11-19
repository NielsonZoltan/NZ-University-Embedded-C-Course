---
tags: [reference, function, hal, module-flash]
status: stub
gen: 1d818c51f31f
---
# HAL_FLASH_EndOfOperationCallback

**FLASH end of operation interrupt callback.**

```c
void HAL_FLASH_EndOfOperationCallback(uint32_t ReturnValue);
```

## Parameters
- `ReturnValue`: The value saved in this parameter depends on the ongoing procedure Mass Erase: Bank number which has been requested to erase Page Erase: Page which has been erased (if 0xFFFFFFFF, it means that all the selected pages have been erased) Program: Address which was selected for data program

## Returns
None

## Related
- [[HAL FLASH Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_flash.c`
