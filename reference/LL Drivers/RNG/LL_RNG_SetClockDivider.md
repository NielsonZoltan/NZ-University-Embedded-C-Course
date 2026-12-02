---
tags: [reference, function, ll, module-rng]
status: stub
gen: 225f10746390
---
# LL_RNG_SetClockDivider

**Set RNG Clock divider factor**

```c
void LL_RNG_SetClockDivider(RNG_TypeDef *RNGx, uint32_t Divider);
```

## Parameters
- `RNGx`: RNG Instance
- `Divider`: can be one of the following values: LL_RNG_CLKDIV_BY_1 LL_RNG_CLKDIV_BY_2 LL_RNG_CLKDIV_BY_4 LL_RNG_CLKDIV_BY_8 LL_RNG_CLKDIV_BY_16 LL_RNG_CLKDIV_BY_32 LL_RNG_CLKDIV_BY_64 LL_RNG_CLKDIV_BY_128 LL_RNG_CLKDIV_BY_256 LL_RNG_CLKDIV_BY_512 LL_RNG_CLKDIV_BY_1024 LL_RNG_CLKDIV_BY_2048 LL_RNG_CLKDIV_BY_4096 LL_RNG_CLKDIV_BY_8192 LL_RNG_CLKDIV_BY_16384 LL_RNG_CLKDIV_BY_32768

## Returns
None

## Registers it touches
- [[RNG_CR]] (`CR` `CLKDIV`)

## Related
- [[LL RNG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rng.h`
