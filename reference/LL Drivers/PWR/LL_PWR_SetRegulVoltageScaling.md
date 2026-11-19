---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 0c1513c9be2f
---
# LL_PWR_SetRegulVoltageScaling

**Set the main internal regulator output voltage**

```c
void LL_PWR_SetRegulVoltageScaling(uint32_t VoltageScaling);
```

## Parameters
- `VoltageScaling`: This parameter can be one of the following values: LL_PWR_REGU_VOLTAGE_SCALE1 LL_PWR_REGU_VOLTAGE_SCALE2

## Returns
None

## Notes from ST
- This configuration may be completed with LL_PWR_EnableRange1BoostMode() on STM32L4Rx/STM32L4Sx devices.

## Registers it touches
- [[PWR_CR1.VOS]] (`CR1` `VOS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
