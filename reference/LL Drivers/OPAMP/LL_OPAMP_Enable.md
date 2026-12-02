---
tags: [reference, function, ll, module-opamp]
status: stub
gen: a14d2380fd4b
---
# LL_OPAMP_Enable

**Enable OPAMP instance.**

```c
void LL_OPAMP_Enable(OPAMP_TypeDef *OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
None

## Notes from ST
- After enable from off state, OPAMP requires a delay to fulfill wake up time specification. Refer to device datasheet, parameter "tWAKEUP".

## Registers it touches
- `CSR` `OPAMPXEN`

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.h`
