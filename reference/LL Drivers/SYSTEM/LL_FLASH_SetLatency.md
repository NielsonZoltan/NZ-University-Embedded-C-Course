---
tags: [reference, function, ll, module-system]
status: stub
gen: 5c485945ce5e
---
# LL_FLASH_SetLatency

**Set FLASH Latency**

```c
void LL_FLASH_SetLatency(uint32_t Latency);
```

## Parameters
- `Latency`: This parameter can be one of the following values: LL_FLASH_LATENCY_0 LL_FLASH_LATENCY_1 LL_FLASH_LATENCY_2 LL_FLASH_LATENCY_3 LL_FLASH_LATENCY_4 LL_FLASH_LATENCY_5 (*) LL_FLASH_LATENCY_6 (*) LL_FLASH_LATENCY_7 (*) LL_FLASH_LATENCY_8 (*) LL_FLASH_LATENCY_9 (*) LL_FLASH_LATENCY_10 (*) LL_FLASH_LATENCY_11 (*) LL_FLASH_LATENCY_12 (*) LL_FLASH_LATENCY_13 (*) LL_FLASH_LATENCY_14 (*) LL_FLASH_LATENCY_15 (*) (*) value not defined in all devices.

## Returns
None

## Registers it touches
- `FLASH_ACR` `LATENCY`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
