---
tags: [reference, function, ll, module-system]
status: stub
gen: 6eee3be15fca
---
# LL_FLASH_DisableSleepPowerDown

**Disable Flash Power-down mode during Sleep or Low-power sleep mode**

```c
void LL_FLASH_DisableSleepPowerDown(void);
```

## Returns
None

## Registers it touches
- `FLASH_ACR` `SLEEP_PD`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
