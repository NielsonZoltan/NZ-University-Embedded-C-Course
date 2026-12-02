---
tags: [reference, function, hal, module-rcc]
status: stub
gen: acd25d85e28f
---
# HAL_RCC_ClockConfig

**Initialize the CPU, AHB and APB busses clocks according to the specified parameters in the RCC_ClkInitStruct.**

```c
HAL_StatusTypeDef HAL_RCC_ClockConfig(const RCC_ClkInitTypeDef *RCC_ClkInitStruct, uint32_t FLatency);
```

## Parameters
- `RCC_ClkInitStruct`: pointer to an RCC_OscInitTypeDef structure that contains the configuration information for the RCC peripheral.
- `FLatency`: FLASH Latency This parameter can be one of the following values: FLASH_LATENCY_0 FLASH 0 Latency cycle FLASH_LATENCY_1 FLASH 1 Latency cycle FLASH_LATENCY_2 FLASH 2 Latency cycles FLASH_LATENCY_3 FLASH 3 Latency cycles FLASH_LATENCY_4 FLASH 4 Latency cycles

## Returns
None

## Notes from ST
- The SystemCoreClock CMSIS variable is used to store System Clock Frequency and updated by HAL_RCC_GetHCLKFreq() function called within this function
- The MSI is used by default as system clock source after startup from Reset, wake-up from STANDBY mode. After restart from Reset, the MSI frequency is set to its default value 4 MHz.
- The HSI can be selected as system clock source after from STOP modes or in case of failure of the HSE used directly or indirectly as system clock (if the Clock Security System CSS is enabled).
- A switch from one clock source to another occurs only if the target clock source is ready (clock stable after startup delay or PLL locked). If a clock source which is not yet ready is selected, the switch will occur when the clock source is ready.
- You can use HAL_RCC_GetClockConfig() function to know which clock is currently used as system clock source.
- Depending on the device voltage range, the software has to set correctly HPRE[3:0] bits to ensure that HCLK not exceed the maximum allowed frequency (for more details refer to section above "Initialization/de-initialization functions")

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
