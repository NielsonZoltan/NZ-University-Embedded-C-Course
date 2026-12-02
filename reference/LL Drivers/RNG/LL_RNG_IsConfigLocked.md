---
tags: [reference, function, ll, module-rng]
status: stub
gen: ed20f5ca5d11
---
# LL_RNG_IsConfigLocked

**Check if RNG Config Lock is enabled**

```c
uint32_t LL_RNG_IsConfigLocked(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RNG_CR]] (`CR` `CONFIGLOCK`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
