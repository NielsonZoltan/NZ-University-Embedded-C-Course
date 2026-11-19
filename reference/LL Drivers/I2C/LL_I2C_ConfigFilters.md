---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 320d7e4af9e0
---
# LL_I2C_ConfigFilters

**Configure Noise Filters (Analog and Digital).**

```c
void LL_I2C_ConfigFilters(I2C_TypeDef *I2Cx, uint32_t AnalogFilter, uint32_t DigitalFilter);
```

## Parameters
- `I2Cx`: I2C Instance.
- `AnalogFilter`: This parameter can be one of the following values: LL_I2C_ANALOGFILTER_ENABLE LL_I2C_ANALOGFILTER_DISABLE
- `DigitalFilter`: This parameter must be a value between Min_Data=0x00 (Digital filter disabled) and Max_Data=0x0F (Digital filter enabled and filtering capability up to 15*ti2cclk). This parameter is used to configure the digital noise filter on SDA and SCL input. The digital filter will filter spikes with a length of up to DNF[3:0]*ti2cclk.

## Returns
None

## Notes from ST
- If the analog filter is also enabled, the digital filter is added to analog filter. The filters can only be programmed when the I2C is disabled (PE = 0).

## Registers it touches
- [[I2C1_CR1.DNF]] (`CR1` `DNF`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
