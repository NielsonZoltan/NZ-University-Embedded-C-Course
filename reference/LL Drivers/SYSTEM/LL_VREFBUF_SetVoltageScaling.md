---
tags: [reference, function, ll, module-system]
status: stub
gen: b2e8161d84f3
---
# LL_VREFBUF_SetVoltageScaling

**Set the Voltage reference scale**

```c
void LL_VREFBUF_SetVoltageScaling(uint32_t Scale);
```

## Parameters
- `Scale`: This parameter can be one of the following values: LL_VREFBUF_VOLTAGE_SCALE0 LL_VREFBUF_VOLTAGE_SCALE1

## Returns
None

## Registers it touches
- `VREFBUF_CSR` `VRS`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
