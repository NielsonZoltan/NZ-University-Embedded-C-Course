---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 3e956ce8b455
---
# LL_PWR_GetSRAM2ContentRetention

**Get SRAM2 content retention in Standby mode**

```c
uint32_t LL_PWR_GetSRAM2ContentRetention(void);
```

## Returns
Returned value can be one of the following values:

## Notes from ST
- LL_PWR_4KBYTES_SRAM2_RETENTION parameter is not available on all devices

## Registers it touches
- [[PWR_CR3.RRS]] (`CR3` `RRS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
