---
tags: [reference, function, ll, module-rng]
status: stub
gen: c140ec1f70a1
---
# LL_RNG_SetHealthConfig

**Set RNG Health Test Control**

```c
void LL_RNG_SetHealthConfig(RNG_TypeDef *RNGx, uint32_t HTCFG);
```

## Parameters
- `RNGx`: RNG Instance
- `HTCFG`: can be values of 32 bits

## Returns
None

## Registers it touches
- `HTCR` `HTCFG`

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
