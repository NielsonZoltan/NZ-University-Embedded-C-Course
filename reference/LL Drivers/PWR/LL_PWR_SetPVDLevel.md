---
tags: [reference, function, ll, module-pwr]
status: stub
gen: d421ad9ec27e
---
# LL_PWR_SetPVDLevel

**Configure the voltage threshold detected by the Power Voltage Detector**

```c
void LL_PWR_SetPVDLevel(uint32_t PVDLevel);
```

## Parameters
- `PVDLevel`: This parameter can be one of the following values: LL_PWR_PVDLEVEL_0 LL_PWR_PVDLEVEL_1 LL_PWR_PVDLEVEL_2 LL_PWR_PVDLEVEL_3 LL_PWR_PVDLEVEL_4 LL_PWR_PVDLEVEL_5 LL_PWR_PVDLEVEL_6 LL_PWR_PVDLEVEL_7

## Returns
None

## Registers it touches
- [[PWR_CR2.PLS]] (`CR2` `PLS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
