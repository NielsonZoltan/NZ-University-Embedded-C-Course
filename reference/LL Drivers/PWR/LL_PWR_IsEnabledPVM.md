---
tags: [reference, function, ll, module-pwr]
status: stub
gen: fa1c08fc8e32
---
# LL_PWR_IsEnabledPVM

**Check if Power Voltage Monitoring is enabled on a peripheral**

```c
uint32_t LL_PWR_IsEnabledPVM(uint32_t PeriphVoltage);
```

## Parameters
- `PeriphVoltage`: This parameter can be one of the following values: LL_PWR_PVM_VDDUSB_1_2V (*) LL_PWR_PVM_VDDIO2_0_9V (*) LL_PWR_PVM_VDDA_1_62V LL_PWR_PVM_VDDA_2_2V (*) value not defined in all devices

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR2.PVME4]] (`CR2` `PVME4`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
