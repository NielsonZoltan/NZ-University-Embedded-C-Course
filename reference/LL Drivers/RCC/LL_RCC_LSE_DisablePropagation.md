---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 1c5f17420b08
---
# LL_RCC_LSE_DisablePropagation

**Disable LSE oscillator propagation**

```c
void LL_RCC_LSE_DisablePropagation(void);
```

## Returns
None

## Notes from ST
- LSE clock is not propagated to any peripheral except to RTC which remains clocked
- A 2 LSE-clock delay is needed for LSESYSDIS setting to be taken into account

## Registers it touches
- [[RCC_BDCR]] (`BDCR` `LSESYSDIS`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
