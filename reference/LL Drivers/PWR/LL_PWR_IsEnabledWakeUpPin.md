---
tags: [reference, function, ll, module-pwr]
status: stub
gen: dcfc470004a5
---
# LL_PWR_IsEnabledWakeUpPin

**Check if the WakeUp PINx functionality is enabled**

```c
uint32_t LL_PWR_IsEnabledWakeUpPin(uint32_t WakeUpPin);
```

## Parameters
- `WakeUpPin`: This parameter can be one of the following values: LL_PWR_WAKEUP_PIN1 LL_PWR_WAKEUP_PIN2 LL_PWR_WAKEUP_PIN3 LL_PWR_WAKEUP_PIN4 LL_PWR_WAKEUP_PIN5

## Returns
State of bit (1 or 0).

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
