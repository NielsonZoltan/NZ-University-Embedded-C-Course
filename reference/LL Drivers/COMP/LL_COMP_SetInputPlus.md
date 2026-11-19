---
tags: [reference, function, ll, module-comp]
status: stub
gen: 0f49f10db810
---
# LL_COMP_SetInputPlus

**Set comparator input plus (non-inverting).**

```c
void LL_COMP_SetInputPlus(COMP_TypeDef *COMPx, uint32_t InputPlus);
```

## Parameters
- `COMPx`: Comparator instance
- `InputPlus`: This parameter can be one of the following values: LL_COMP_INPUT_PLUS_IO1 LL_COMP_INPUT_PLUS_IO2 LL_COMP_INPUT_PLUS_IO3 (*) (*) Parameter not available on all devices.

## Returns
None

## Notes from ST
- In case of comparator input selected to be connected to IO: GPIO pins are specific to each comparator instance. Refer to description of parameters or to reference manual.

## Registers it touches
- `CSR` `INPSEL`

## Related
- [[LL COMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_comp.h`
