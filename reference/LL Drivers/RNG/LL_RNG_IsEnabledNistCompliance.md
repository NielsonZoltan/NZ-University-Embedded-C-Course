---
tags: [reference, function, ll, module-rng]
status: stub
gen: 915882c21da1
---
# LL_RNG_IsEnabledNistCompliance

**Check if NIST Compliance is enabled**

```c
uint32_t LL_RNG_IsEnabledNistCompliance(const RNG_TypeDef *RNGx);
```

## Parameters
- `RNGx`: RNG Instance

## Returns
State of bit (1 or 0).

## Registers it touches
- [[RNG_CR]] (`CR` `NISTC`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
