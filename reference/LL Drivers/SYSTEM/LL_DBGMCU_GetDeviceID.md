---
tags: [reference, function, ll, module-system]
status: stub
gen: 6618634d5253
---
# LL_DBGMCU_GetDeviceID

**Return the device identifier**

```c
uint32_t LL_DBGMCU_GetDeviceID(void);
```

## Returns
Values between Min_Data=0x00 and Max_Data=0xFFFF (ex: device ID is 0x6415)

## Registers it touches
- `DBGMCU_IDCODE` `DEV_ID`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
