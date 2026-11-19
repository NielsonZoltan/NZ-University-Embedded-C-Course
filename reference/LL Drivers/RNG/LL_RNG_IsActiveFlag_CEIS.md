---
tags: [reference, function, ll, module-rng]
status: stub
gen: 699cc02dd32a
---
# LL_RNG_IsActiveFlag_CEIS

**Indicate if the Clock Error Interrupt Status Flag is set or not**

```c
uint32_t LL_RNG_IsActiveFlag_CEIS(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RNG_SR.CEIS]] (`SR` `CEIS`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
