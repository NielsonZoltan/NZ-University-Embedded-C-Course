---
tags: [reference, function, hal, module-rcc]
status: stub
gen: deeb42ce74fd
---
# HAL_RCCEx_OCTOSPIDelayConfig

**Configure OCTOSPI instances DQS delays.**

```c
void HAL_RCCEx_OCTOSPIDelayConfig(uint32_t Delay1, uint32_t Delay2);
```

## Parameters
- `Delay1`: OCTOSPI1 DQS delay
- `Delay2`: OCTOSPI2 DQS delay

## Returns
None

## Notes from ST
- Delay parameters stand for unitary delays from 0 to 15. Actual delay is Delay1 or Delay2 + 1.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
