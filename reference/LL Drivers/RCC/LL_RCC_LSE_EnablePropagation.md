---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 8f0dba1f4c04
---
# LL_RCC_LSE_EnablePropagation

**Enable LSE oscillator propagation**

```c
void LL_RCC_LSE_EnablePropagation(void);
```

## Returns
None

## Notes from ST
- A 2 LSE-clock delay is needed for LSESYSDIS resetting to be taken into account

## Registers it touches
- [[RCC_BDCR]] (`BDCR` `LSESYSDIS`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
