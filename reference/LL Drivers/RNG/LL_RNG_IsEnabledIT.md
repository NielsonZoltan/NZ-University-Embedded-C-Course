---
tags: [reference, function, ll, module-rng]
status: stub
gen: 8b9b90656f03
---
# LL_RNG_IsEnabledIT

**Check if Random Number Generator Interrupt is enabled (applies for either Seed error, Clock Error or Data ready interrupts)**

```c
uint32_t LL_RNG_IsEnabledIT(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RNG_CR.IE]] (`CR` `IE`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
