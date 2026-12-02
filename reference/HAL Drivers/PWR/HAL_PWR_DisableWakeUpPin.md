---
tags: [reference, function, hal, module-pwr]
status: stub
gen: b89d4a86dd8d
---
# HAL_PWR_DisableWakeUpPin

**Disable the WakeUp PINx functionality.**

```c
void HAL_PWR_DisableWakeUpPin(uint32_t WakeUpPinx);
```

## Parameters
- `WakeUpPinx`: : Specifies the Power Wake-Up pin to disable. This parameter can be one of the following values: PWR_WAKEUP_PIN1, PWR_WAKEUP_PIN2, PWR_WAKEUP_PIN3, PWR_WAKEUP_PIN4, PWR_WAKEUP_PIN5

## Returns
None

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
