---
tags: [reference, function, ll, module-rng]
status: stub
gen: 9e5c131e1e01
---
# LL_RNG_SetConfig1

**Set RNG Config1 Configuration field value**

```c
void LL_RNG_SetConfig1(RNG_TypeDef *RNGx, uint32_t Config1);
```

## Parameters
- `RNGx`: RNG Instance
- `Config1`: Value between 0 and 0x3F

## Returns
None

## Registers it touches
- [[RNG_CR]] (`CR` `RNG_CONFIG1`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
