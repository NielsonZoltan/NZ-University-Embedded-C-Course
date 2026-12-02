---
tags: [reference, function, ll, module-pwr]
status: stub
gen: a57d1e74ed7d
---
# LL_PWR_IsEnabledRange1BoostMode

**Check if the main regulator voltage range 1 boost mode is enabled**

```c
uint32_t LL_PWR_IsEnabledRange1BoostMode(void);
```

## Returns
Inverted state of bit (0 or 1).

## Registers it touches
- `CR5` `R1MODE`

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
