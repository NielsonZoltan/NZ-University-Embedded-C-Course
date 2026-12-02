---
tags: [reference, function, ll, module-utils]
status: stub
gen: 73d261a809ee
---
# LL_PLL_ConfigSystemClock_HSI

**This function configures system clock at maximum frequency with HSI as clock source of the PLL**

```c
ErrorStatus LL_PLL_ConfigSystemClock_HSI(LL_UTILS_PLLInitTypeDef *UTILS_PLLInitStruct, LL_UTILS_ClkInitTypeDef *UTILS_ClkInitStruct);
```

## Parameters
- `UTILS_PLLInitStruct`: pointer to a @ref LL_UTILS_PLLInitTypeDef structure that contains the configuration information for the PLL.
- `UTILS_ClkInitStruct`: pointer to a @ref LL_UTILS_ClkInitTypeDef structure that contains the configuration information for the BUS prescalers.

## Returns
An ErrorStatus enumeration value: - SUCCESS: Max frequency configuration done - ERROR: Max frequency configuration not done

## Notes from ST
- The application need to ensure that PLL, PLLSAI1 and/or PLLSAI2 are disabled.
- Function is based on the following formula: - PLL output frequency = (((HSI frequency / PLLM) * PLLN) / PLLR) - PLLM: ensure that the VCO input frequency ranges from 4 to 16 MHz (PLLVCO_input = HSI frequency / PLLM) - PLLN: ensure that the VCO output frequency is between 64 and 344 MHz (PLLVCO_output = PLLVCO_input * PLLN) - PLLR: ensure that max frequency at 120000000 Hz is reach (PLLVCO_output / PLLR)

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.c`
