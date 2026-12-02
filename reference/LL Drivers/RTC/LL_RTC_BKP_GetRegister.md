---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 63967d0fcbd9
---
# LL_RTC_BKP_GetRegister

**Reads data from the specified RTC Backup data Register.**

```c
uint32_t LL_RTC_BKP_GetRegister(TAMP_TypeDef *TAMPx, uint32_t BackupRegister);
```

## Parameters
- `TAMPx`: RTC Instance
- `BackupRegister`: This parameter can be one of the following values: LL_RTC_BKP_DR0 LL_RTC_BKP_DR1 LL_RTC_BKP_DR2 LL_RTC_BKP_DR3 LL_RTC_BKP_DR4

## Returns
Value between Min_Data=0x00 and Max_Data=0xFFFFFFFF

## Registers it touches
- `TAMP_BKPxR` `BKP`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
