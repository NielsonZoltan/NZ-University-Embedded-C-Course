---
tags: [reference, function, hal, module-rtc]
status: stub
gen: 8d07293a9022
---
# HAL_RTCEx_BKUPWrite

**Write a data in a specified RTC Backup data register.**

```c
void HAL_RTCEx_BKUPWrite(RTC_HandleTypeDef *hrtc, uint32_t BackupRegister, uint32_t Data);
```

## Parameters
- `hrtc`: RTC handle
- `BackupRegister`: RTC Backup data Register number. This parameter can be: RTC_BKP_DRx where x can be from 0 to 31 to specify the register.
- `Data`: Data to be written in the specified Backup data register.

## Returns
None

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
