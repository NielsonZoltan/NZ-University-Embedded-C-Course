---
tags: [reference, function, ll, module-rng]
status: stub
gen: 9fbc8425208b
---
# LL_RNG_IsActiveFlag_SEIS

**Indicate if the Seed Error Interrupt Status Flag is set or not**

```c
uint32_t LL_RNG_IsActiveFlag_SEIS(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RNG_SR.SEIS]] (`SR` `SEIS`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
