---
tags: [reference, function, ll, module-utils]
status: stub
gen: 0ef39dba8437
---
# LL_PLL_ConfigSystemClock_HSE

**This function configures system clock with HSE as clock source of the PLL**

```c
ErrorStatus LL_PLL_ConfigSystemClock_HSE(uint32_t HSEFrequency, uint32_t HSEBypass, LL_UTILS_PLLInitTypeDef *UTILS_PLLInitStruct, LL_UTILS_ClkInitTypeDef *UTILS_ClkInitStruct);
```

## Parameters
- `HSEFrequency`: Value between Min_Data = 4000000 and Max_Data = 48000000
- `HSEBypass`: This parameter can be one of the following values: LL_UTILS_HSEBYPASS_ON LL_UTILS_HSEBYPASS_OFF
- `UTILS_PLLInitStruct`: pointer to a @ref LL_UTILS_PLLInitTypeDef structure that contains the configuration information for the PLL.
- `UTILS_ClkInitStruct`: pointer to a @ref LL_UTILS_ClkInitTypeDef structure that contains the configuration information for the BUS prescalers.

## Returns
An ErrorStatus enumeration value: - SUCCESS: Max frequency configuration done - ERROR: Max frequency configuration not done

## Notes from ST
- The application need to ensure that PLL, PLLSAI1 and/or PLLSAI2 are disabled.
- Function is based on the following formula: - PLL output frequency = (((HSE frequency / PLLM) * PLLN) / PLLR) - PLLM: ensure that the VCO input frequency ranges from 4 to 16 MHz (PLLVCO_input = HSE frequency / PLLM) - PLLN: ensure that the VCO output frequency is between 64 and 344 MHz (PLLVCO_output = PLLVCO_input * PLLN) - PLLR: ensure that max frequency at 120000000 Hz is reached (PLLVCO_output / PLLR)

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.c`
