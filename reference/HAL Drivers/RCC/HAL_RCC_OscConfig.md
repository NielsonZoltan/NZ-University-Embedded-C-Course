---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 6c845eada177
---
# HAL_RCC_OscConfig

**Initialize the RCC Oscillators according to the specified parameters in the RCC_OscInitTypeDef.**

```c
HAL_StatusTypeDef HAL_RCC_OscConfig(RCC_OscInitTypeDef *RCC_OscInitStruct);
```

## Parameters
- `RCC_OscInitStruct`: pointer to an RCC_OscInitTypeDef structure that contains the configuration information for the RCC Oscillators.

## Returns
HAL status

## Notes from ST
- The PLL is not disabled when used as system clock.
- The PLL source is not updated when used as PLLSAI(s) clock source.
- Transitions LSE Bypass to LSE On and LSE On to LSE Bypass are not supported by this macro. User should request a transition to LSE Off first and then LSE On or LSE Bypass.
- Transition HSE Bypass to HSE On and HSE On to HSE Bypass are not supported by this macro. User should request a transition to HSE Off first and then HSE On or HSE Bypass.
- If HSE failed to start, HSE should be disabled before recalling HAL_RCC_OscConfig().

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
