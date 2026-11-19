---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 53946fc7d0c4
---
# LL_OPAMP_GetTrimmingValue

**Get OPAMP trimming factor for the selected transistors differential pair NMOS or PMOS, corresponding to the selected power mode.**

```c
uint32_t LL_OPAMP_GetTrimmingValue(OPAMP_TypeDef* OPAMPx, uint32_t PowerMode, uint32_t TransistorsDiffPair);
```

## Parameters
- `OPAMPx`: OPAMP instance
- `PowerMode`: This parameter can be one of the following values: LL_OPAMP_POWERMODE_NORMALPOWER LL_OPAMP_POWERMODE_LOWPOWER
- `TransistorsDiffPair`: This parameter can be one of the following values: LL_OPAMP_TRIMMING_NMOS LL_OPAMP_TRIMMING_PMOS

## Returns
0x0...0x1F

## Registers it touches
- `LPOTR` `TRIMLPOFFSETP`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
