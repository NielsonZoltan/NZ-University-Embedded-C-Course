---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 578fe04e9948
---
# HAL_RCCEx_CRSWaitSynchronization

**Wait for CRS Synchronization status.**

```c
uint32_t HAL_RCCEx_CRSWaitSynchronization(uint32_t Timeout);
```

## Parameters
- `Timeout`: Duration of the timeout

## Returns
Combination of Synchronization status This parameter can be a combination of the following values:

## Notes from ST
- Timeout is based on the maximum time to receive a SYNC event based on synchronization frequency.
- If Timeout set to HAL_MAX_DELAY, HAL_TIMEOUT will be never returned.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
