---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 5ac9912cc33c
---
# HAL_RCC_DeInit

**Reset the RCC clock configuration to the default reset state.**

```c
HAL_StatusTypeDef HAL_RCC_DeInit(void);
```

## Returns
HAL status

## Notes from ST
- The default reset state of the clock configuration is given below: - MSI ON and used as system clock source - HSE, HSI, PLL, PLLSAI1 and PLLSAI2 OFF - AHB, APB1 and APB2 prescalers set to 1. - CSS, MCO1 OFF - All interrupts disabled - All interrupt and reset flags cleared
- This function does not modify the configuration of the - Peripheral clock sources - LSI, LSE and RTC clocks (Backup domain)

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
