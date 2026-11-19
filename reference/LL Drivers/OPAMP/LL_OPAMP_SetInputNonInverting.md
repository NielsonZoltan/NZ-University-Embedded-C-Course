---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 2571bb82a1c0
---
# LL_OPAMP_SetInputNonInverting

**Set OPAMP non-inverting input connection.**

```c
void LL_OPAMP_SetInputNonInverting(OPAMP_TypeDef *OPAMPx, uint32_t InputNonInverting);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `InputNonInverting`: This parameter can be one of the following values: LL_OPAMP_INPUT_NONINVERT_IO0 LL_OPAMP_INPUT_NONINV_DAC1_CH1

## Returns
None

## Registers it touches
- `CSR` `VPSEL`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
