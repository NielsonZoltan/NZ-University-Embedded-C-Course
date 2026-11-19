---
tags: [reference, function, ll, module-rng]
status: stub
gen: cfdb2b5ceac2
---
# LL_RNG_IsActiveFlag_CECS

**Indicate if the Clock Error Current Status Flag is set or not**

```c
uint32_t LL_RNG_IsActiveFlag_CECS(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RNG_SR.CECS]] (`SR` `CECS`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
