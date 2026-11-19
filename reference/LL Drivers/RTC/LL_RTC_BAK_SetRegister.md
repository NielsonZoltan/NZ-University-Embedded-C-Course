---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 553095d691f2
---
# LL_RTC_BAK_SetRegister

**Writes a data in a specified RTC Backup data register.**

```c
void LL_RTC_BAK_SetRegister(RTC_TypeDef *RTCx, uint32_t BackupRegister, uint32_t Data);
```

## Parameters
- `RTCx`: RTC Instance
- `BackupRegister`: This parameter can be one of the following values: LL_RTC_BKP_DR0 LL_RTC_BKP_DR1 LL_RTC_BKP_DR2 LL_RTC_BKP_DR3 LL_RTC_BKP_DR4 LL_RTC_BKP_DR5 LL_RTC_BKP_DR6 LL_RTC_BKP_DR7 LL_RTC_BKP_DR8 LL_RTC_BKP_DR9 LL_RTC_BKP_DR10 LL_RTC_BKP_DR11 LL_RTC_BKP_DR12 LL_RTC_BKP_DR13 LL_RTC_BKP_DR14 LL_RTC_BKP_DR15 LL_RTC_BKP_DR16 LL_RTC_BKP_DR17 LL_RTC_BKP_DR18 LL_RTC_BKP_DR19 LL_RTC_BKP_DR20 LL_RTC_BKP_DR21 LL_RTC_BKP_DR22 LL_RTC_BKP_DR23 LL_RTC_BKP_DR24 LL_RTC_BKP_DR25 LL_RTC_BKP_DR26 LL_RTC_BKP_DR27 LL_RTC_BKP_DR28 LL_RTC_BKP_DR29 LL_RTC_BKP_DR30 LL_RTC_BKP_DR31
- `Data`: Value between Min_Data=0x00 and Max_Data=0xFFFFFFFF

## Returns
None

## Registers it touches
- `BKPxR` `BKP`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
