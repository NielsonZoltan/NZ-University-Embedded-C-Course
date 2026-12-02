---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 77edafd47995
---
# LL_LPTIM_StartCounter

**Starts the LPTIM counter in the desired mode.**

```c
void LL_LPTIM_StartCounter(LPTIM_TypeDef *LPTIMx, uint32_t OperatingMode);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance
- `OperatingMode`: This parameter can be one of the following values: LL_LPTIM_OPERATING_MODE_CONTINUOUS LL_LPTIM_OPERATING_MODE_ONESHOT

## Returns
None

## Notes from ST
- LPTIM instance must be enabled before starting the counter.
- It is possible to change on the fly from One Shot mode to Continuous mode.

## Registers it touches
- [[LPTIM1_CR.SNGSTRT]] (`CR` `SNGSTRT`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
