---
tags: [reference, function, ll, module-pwr]
status: stub
gen: d49ae2fd0f50
---
# LL_PWR_SetBattChargResistor

**Set the resistor impedance**

```c
void LL_PWR_SetBattChargResistor(uint32_t Resistor);
```

## Parameters
- `Resistor`: This parameter can be one of the following values: LL_PWR_BATT_CHARG_RESISTOR_5K LL_PWR_BATT_CHARGRESISTOR_1_5K

## Returns
None

## Registers it touches
- [[PWR_CR4.VBRS]] (`CR4` `VBRS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
