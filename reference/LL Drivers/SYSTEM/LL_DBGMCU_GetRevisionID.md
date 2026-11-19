---
tags: [reference, function, ll, module-system]
status: stub
gen: 1e3c99c3df7b
---
# LL_DBGMCU_GetRevisionID

**Return the device revision identifier**

```c
uint32_t LL_DBGMCU_GetRevisionID(void);
```

## Returns
Values between Min_Data=0x00 and Max_Data=0xFFFF

## Notes from ST
- This field indicates the revision of the device.

## Registers it touches
- `DBGMCU_IDCODE` `REV_ID`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
