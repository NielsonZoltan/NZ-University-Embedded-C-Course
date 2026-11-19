---
tags: [reference, function, ll, module-comp]
status: stub
gen: b4b91c3c9d8f
---
# LL_COMP_ConfigInputs

**Set comparator inputs minus (inverting) and plus (non-inverting).**

```c
void LL_COMP_ConfigInputs(COMP_TypeDef *COMPx, uint32_t InputMinus, uint32_t InputPlus);
```

## Parameters
- `COMPx`: Comparator instance
- `InputMinus`: This parameter can be one of the following values: LL_COMP_INPUT_MINUS_1_4VREFINT LL_COMP_INPUT_MINUS_1_2VREFINT LL_COMP_INPUT_MINUS_3_4VREFINT LL_COMP_INPUT_MINUS_VREFINT LL_COMP_INPUT_MINUS_DAC1_CH1 LL_COMP_INPUT_MINUS_DAC1_CH2 (*) LL_COMP_INPUT_MINUS_IO1 LL_COMP_INPUT_MINUS_IO2 LL_COMP_INPUT_MINUS_IO3 (*) LL_COMP_INPUT_MINUS_IO4 (*) LL_COMP_INPUT_MINUS_IO5 (*) (*) Parameter not available on all devices.
- `InputPlus`: This parameter can be one of the following values: LL_COMP_INPUT_PLUS_IO1 LL_COMP_INPUT_PLUS_IO2 LL_COMP_INPUT_PLUS_IO3 (*) (*) Parameter not available on all devices.

## Returns
None

## Notes from ST
- In case of comparator input selected to be connected to IO: GPIO pins are specific to each comparator instance. Refer to description of parameters or to reference manual.
- On this STM32 series, scaler bridge is configurable: to optimize power consumption, this function enables the voltage scaler bridge only when required (when selecting comparator input based on VrefInt: VrefInt or subdivision of VrefInt). - For scaler bridge power consumption values, refer to device datasheet, parameter "IDDA(SCALER)". - Voltage scaler requires a delay for voltage stabilization. Refer to device datasheet, parameter "tSTART_SCALER". - Scaler bridge is common for all comparator instances, therefore if at least one of the comparator instance is requiring the scaler bridge, it remains enabled.

## Registers it touches
- `CSR` `SCALEN`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
