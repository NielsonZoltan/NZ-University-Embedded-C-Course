---
tags: [reference, function, ll, module-rcc]
status: stub
gen: b04c5a3c6379
---
# LL_RCC_DeInit

**Reset the RCC clock configuration to the default reset state.**

```c
ErrorStatus LL_RCC_DeInit(void);
```

## Returns
An ErrorStatus enumeration value: - SUCCESS: RCC registers are de-initialized - ERROR: not applicable

## Notes from ST
- The default reset state of the clock configuration is given below: - MSI ON and used as system clock source - HSE, HSI, PLL, PLLSAI1 and PLLSAI2 OFF - AHB, APB1 and APB2 prescaler set to 1. - CSS, MCO OFF - All interrupts disabled
- This function doesn't modify the configuration of the - Peripheral clocks - LSI, LSE and RTC clocks

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
