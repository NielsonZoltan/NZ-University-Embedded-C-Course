---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 996e09072700
---
# LL_PWR_SetPowerMode

**Set Low-Power mode**

```c
void LL_PWR_SetPowerMode(uint32_t LowPowerMode);
```

## Parameters
- `LowPowerMode`: This parameter can be one of the following values: LL_PWR_MODE_STOP0 LL_PWR_MODE_STOP1 LL_PWR_MODE_STOP2 LL_PWR_MODE_STANDBY LL_PWR_MODE_SHUTDOWN

## Returns
None

## Registers it touches
- [[PWR_CR1.LPMS]] (`CR1` `LPMS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
