---
tags: [reference, function, ll, module-system]
status: stub
gen: 1590926dbc71
---
# LL_FLASH_EnableRunPowerDown

**Enable Flash Power-down mode during run mode or Low-power run mode**

```c
void LL_FLASH_EnableRunPowerDown(void);
```

## Returns
None

## Notes from ST
- Flash memory can be put in power-down mode only when the code is executed from RAM
- Flash must not be accessed when power down is enabled
- Flash must not be put in power-down while a program or an erase operation is on-going

## Registers it touches
- `FLASH_PDKEYR` `PDKEY2`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
