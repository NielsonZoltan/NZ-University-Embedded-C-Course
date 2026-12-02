---
tags: [reference, index, ll, module-gpio]
status: stub
gen: e6088599c8a6
---
# LL GPIO Driver

ST's thin, register-level **LL** (low-layer) driver for GPIO. Source files: `stm32l4xx_ll_gpio*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_GPIO_DeInit]] | De-initialize GPIO registers (Registers restored to their default values). |
| [[LL_GPIO_DisablePinAnalogControl]] | Disconnect analog switch to ADC input of several pins for a dedicated port. |
| [[LL_GPIO_EnablePinAnalogControl]] | Connect analog switch to ADC input of several pins for a dedicated port. |
| [[LL_GPIO_GetAFPin_0_7]] | Return gpio alternate function of a dedicated pin from 0 to 7 for a dedicated port. |
| [[LL_GPIO_GetAFPin_8_15]] | Return gpio alternate function of a dedicated pin from 8 to 15 for a dedicated port. |
| [[LL_GPIO_GetPinMode]] | Return gpio mode for a dedicated pin on dedicated port. |
| [[LL_GPIO_GetPinOutputType]] | Return gpio output type for several pins on dedicated port. |
| [[LL_GPIO_GetPinPull]] | Return gpio pull-up or pull-down for a dedicated pin on a dedicated port |
| [[LL_GPIO_GetPinSpeed]] | Return gpio speed for a dedicated pin on dedicated port. |
| [[LL_GPIO_Init]] | Initialize GPIO registers according to the specified parameters in GPIO_InitStruct. |
| [[LL_GPIO_IsAnyPinLocked]] | Return 1 if one of the pin of a dedicated port is locked. else return 0. |
| [[LL_GPIO_IsInputPinSet]] | Return if input data level for several pins of dedicated port is high or low. |
| [[LL_GPIO_IsOutputPinSet]] | Return if input data level for several pins of dedicated port is high or low. |
| [[LL_GPIO_IsPinLocked]] | Return 1 if all pins passed as parameter, of a dedicated port, are locked. else Return 0. |
| [[LL_GPIO_LockPin]] | Lock configuration of several pins for a dedicated port. |
| [[LL_GPIO_ReadInputPort]] | Return full input data register value for a dedicated port. |
| [[LL_GPIO_ReadOutputPort]] | Return full output data register value for a dedicated port. |
| [[LL_GPIO_ResetOutputPin]] | Set several pins to low level on dedicated gpio port. |
| [[LL_GPIO_SetAFPin_0_7]] | Configure gpio alternate function of a dedicated pin from 0 to 7 for a dedicated port. |
| [[LL_GPIO_SetAFPin_8_15]] | Configure gpio alternate function of a dedicated pin from 8 to 15 for a dedicated port. |
| [[LL_GPIO_SetOutputPin]] | Set several pins to high level on dedicated gpio port. |
| [[LL_GPIO_SetPinMode]] | Configure gpio mode for a dedicated pin on dedicated port. |
| [[LL_GPIO_SetPinOutputType]] | Configure gpio output type for several pins on dedicated port. |
| [[LL_GPIO_SetPinPull]] | Configure gpio pull-up or pull-down for a dedicated pin on a dedicated port. |
| [[LL_GPIO_SetPinSpeed]] | Configure gpio speed for a dedicated pin on dedicated port. |
| [[LL_GPIO_StructInit]] | Set each @ref LL_GPIO_InitTypeDef field to default value. |
| [[LL_GPIO_TogglePin]] | Toggle data value for several pin of dedicated port. |
| [[LL_GPIO_WriteOutputPort]] | Write output data register for the port. |

## Related
- [[GPIO]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
