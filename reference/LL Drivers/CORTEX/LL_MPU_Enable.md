---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 622384a617d3
---
# LL_MPU_Enable

**Enable MPU with input options**

```c
void LL_MPU_Enable(uint32_t Options);
```

## Parameters
- `Options`: This parameter can be one of the following values: LL_MPU_CTRL_HFNMI_PRIVDEF_NONE LL_MPU_CTRL_HARDFAULT_NMI LL_MPU_CTRL_PRIVILEGED_DEFAULT LL_MPU_CTRL_HFNMI_PRIVDEF

## Returns
None

## Registers it touches
- `MPU_CTRL` `ENABLE`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
