---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 93a26b64616c
---
# LL_OPAMP_SetInputInverting

**Set OPAMP inverting input connection.**

```c
void LL_OPAMP_SetInputInverting(OPAMP_TypeDef *OPAMPx, uint32_t InputInverting);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `InputInverting`: This parameter can be one of the following values: LL_OPAMP_INPUT_INVERT_IO0 LL_OPAMP_INPUT_INVERT_IO1 LL_OPAMP_INPUT_INVERT_CONNECT_NO

## Returns
None

## Notes from ST
- OPAMP inverting input is used with OPAMP in mode standalone or PGA with external capacitors for filtering circuit. Otherwise (OPAMP in mode follower), OPAMP inverting input is not used (not connected to GPIO pin).

## Registers it touches
- `CSR` `VMSEL`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
