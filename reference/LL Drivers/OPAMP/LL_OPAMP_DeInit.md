---
tags: [reference, function, ll, module-opamp]
status: stub
gen: 3169f5d907bf
---
# LL_OPAMP_DeInit

**De-initialize registers of the selected OPAMP instance to their default reset values.**

```c
ErrorStatus LL_OPAMP_DeInit(OPAMP_TypeDef* OPAMPx);
```

## Parameters
- `OPAMPx`: OPAMP instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: OPAMP registers are de-initialized - ERROR: OPAMP registers are not de-initialized

## Related
- [[LL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_opamp.c`
