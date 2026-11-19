---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 6336c56a1771
---
# LL_PWR_SetSRAM2ContentRetention

**Set SRAM2 content retention in Standby mode**

```c
void LL_PWR_SetSRAM2ContentRetention(uint32_t SRAM2Size);
```

## Parameters
- `SRAM2Size`: This parameter can be one of the following values: LL_PWR_NO_SRAM2_RETENTION LL_PWR_FULL_SRAM2_RETENTION LL_PWR_4KBYTES_SRAM2_RETENTION

## Returns
None

## Notes from ST
- LL_PWR_4KBYTES_SRAM2_RETENTION parameter is not available on all devices
- Setting LL_PWR_NO_SRAM2_RETENTION is same as calling LL_PWR_DisableSRAM2Retention()
- Setting LL_PWR_FULL_SRAM2_RETENTION is same as calling LL_PWR_EnableSRAM2Retention()

## Registers it touches
- [[PWR_CR3.RRS]] (`CR3` `RRS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
