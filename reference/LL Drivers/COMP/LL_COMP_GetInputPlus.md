---
tags: [reference, function, ll, module-comp]
status: stub
gen: 7a66ac453eef
---
# LL_COMP_GetInputPlus

**Get comparator input plus (non-inverting).**

```c
uint32_t LL_COMP_GetInputPlus(const COMP_TypeDef *COMPx);
```

## Parameters
- `COMPx`: Comparator instance

## Returns
Returned value can be one of the following values: (*) Parameter not available on all devices.

## Notes from ST
- In case of comparator input selected to be connected to IO: GPIO pins are specific to each comparator instance. Refer to description of parameters or to reference manual.

## Registers it touches
- `CSR` `INPSEL`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
