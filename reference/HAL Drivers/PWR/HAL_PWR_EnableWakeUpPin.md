---
tags: [reference, function, hal, module-pwr]
status: stub
gen: c26fea915d0c
---
# HAL_PWR_EnableWakeUpPin

**Enable the WakeUp PINx functionality.**

```c
void HAL_PWR_EnableWakeUpPin(uint32_t WakeUpPinPolarity);
```

## Parameters
- `WakeUpPinPolarity`: : Specifies which Wake-Up pin to enable. This parameter can be one of the following legacy values which set the default polarity i.e. detection on high level (rising edge): PWR_WAKEUP_PIN1, PWR_WAKEUP_PIN2, PWR_WAKEUP_PIN3, PWR_WAKEUP_PIN4, PWR_WAKEUP_PIN5 or one of the following value where the user can explicitly specify the enabled pin and the chosen polarity: PWR_WAKEUP_PIN1_HIGH or PWR_WAKEUP_PIN1_LOW PWR_WAKEUP_PIN2_HIGH or PWR_WAKEUP_PIN2_LOW PWR_WAKEUP_PIN3_HIGH or PWR_WAKEUP_PIN3_LOW PWR_WAKEUP_PIN4_HIGH or PWR_WAKEUP_PIN4_LOW PWR_WAKEUP_PIN5_HIGH or PWR_WAKEUP_PIN5_LOW

## Returns
None

## Notes from ST
- PWR_WAKEUP_PINx and PWR_WAKEUP_PINx_HIGH are equivalent.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr.c`
