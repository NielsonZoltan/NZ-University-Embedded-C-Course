---
tags: [reference, function, hal, module-rtc]
status: stub
gen: f0396b083501
---
# HAL_RTCEx_BKUPRead

**Read data from the specified RTC Backup data Register.**

```c
uint32_t HAL_RTCEx_BKUPRead(RTC_HandleTypeDef *hrtc, uint32_t BackupRegister);
```

## Parameters
- `hrtc`: RTC handle
- `BackupRegister`: RTC Backup data Register number. This parameter can be: RTC_BKP_DRx where x can be from 0 to 31 to specify the register.

## Returns
Read value

## Related
- [[HAL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rtc_ex.c`
