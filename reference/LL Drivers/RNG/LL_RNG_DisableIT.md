---
tags: [reference, function, ll, module-rng]
status: stub
gen: b9ec41041a41
---
# LL_RNG_DisableIT

**Disable Random Number Generator Interrupt (applies for either Seed error, Clock Error or Data ready interrupts)**

```c
void LL_RNG_DisableIT(RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
None

## Registers it touches
- [[RNG_CR.IE]] (`CR` `IE`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
