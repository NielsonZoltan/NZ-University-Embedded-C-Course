---
tags: [reference, function, ll, module-rng]
status: stub
gen: b095fb4f348f
---
# LL_RNG_GetClockDivider

**Get RNG Clock divider factor**

```c
uint32_t LL_RNG_GetClockDivider(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[RNG_CR]] (`CR` `CLKDIV`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
