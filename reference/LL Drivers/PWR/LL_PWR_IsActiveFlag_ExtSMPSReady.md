---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 699f327e7cfe
---
# LL_PWR_IsActiveFlag_ExtSMPSReady

**Get Ready Flag for switching to external SMPS**

```c
uint32_t LL_PWR_IsActiveFlag_ExtSMPSReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR1.EXT_SMPS_RDY]] (`SR1` `EXT_SMPS_RDY`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
