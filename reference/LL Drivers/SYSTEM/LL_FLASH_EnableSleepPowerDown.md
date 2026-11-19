---
tags: [reference, function, ll, module-system]
status: stub
gen: 3d1e9098a7d3
---
# LL_FLASH_EnableSleepPowerDown

**Enable Flash Power-down mode during Sleep or Low-power sleep mode**

```c
void LL_FLASH_EnableSleepPowerDown(void);
```

## Returns
None

## Notes from ST
- Flash must not be put in power-down while a program or an erase operation is on-going

## Registers it touches
- `FLASH_ACR` `SLEEP_PD`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
