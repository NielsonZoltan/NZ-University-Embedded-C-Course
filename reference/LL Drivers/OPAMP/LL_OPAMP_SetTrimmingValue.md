---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 8fdcf18974f8
---
# LL_OPAMP_SetTrimmingValue

**Set OPAMP trimming factor for the selected transistors differential pair NMOS or PMOS, corresponding to the selected power mode.**

```c
void LL_OPAMP_SetTrimmingValue(OPAMP_TypeDef* OPAMPx, uint32_t PowerMode, uint32_t TransistorsDiffPair, uint32_t TrimmingValue);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `PowerMode`: This parameter can be one of the following values: LL_OPAMP_POWERMODE_NORMALPOWER LL_OPAMP_POWERMODE_LOWPOWER
- `TransistorsDiffPair`: This parameter can be one of the following values: LL_OPAMP_TRIMMING_NMOS LL_OPAMP_TRIMMING_PMOS
- `TrimmingValue`: 0x00...0x1F

## Returns
None

## Registers it touches
- `LPOTR` `TRIMLPOFFSETP`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
