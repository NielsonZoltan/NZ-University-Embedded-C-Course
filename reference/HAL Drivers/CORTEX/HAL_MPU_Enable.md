---
tags: [reference, function, hal, module-cortex]
status: stub
gen: c8716718d242
---
# HAL_MPU_Enable

**Enable the MPU.**

```c
void HAL_MPU_Enable(uint32_t MPU_Control);
```

## Parameters
- `MPU_Control`: : Specifies the control mode of the MPU during hard fault, NMI, FAULTMASK and privileged accessto the default memory This parameter can be one of the following values: MPU_HFNMI_PRIVDEF_NONE MPU_HARDFAULT_NMI MPU_PRIVILEGED_DEFAULT MPU_HFNMI_PRIVDEF

## Returns
None

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
